//! One landmark file in one rANS stream. Each frame stores the original
//! length as a varint and the CRC-32 of the original bytes. BL01 puts it
//! first. The later frames put it last. BL03 adds sequence prediction.
use crate::history::History;
use crate::packed::Prior;
use crate::rans::Dec;
use crate::solid::{CONTEXTS, Solids};
use alloc::vec::Vec;

pub fn prior() -> Option<Prior> { Prior::read(include_bytes!("solid.bin"), CONTEXTS) }

#[derive(Clone, Copy, Eq, PartialEq)]
pub enum Format { First, Compact, History }

impl Format {
    pub fn checksum(self, prior: &Prior, raw: &[u8]) -> [u8; 4] {
        let crc = prior.checksum.sum(raw);
        // BL03 stores the CRC register before its final complement. This
        // separates the trailers even if a short file made no predictions.
        (if self == Self::History { !crc } else { crc }).to_le_bytes()
    }
}

pub fn decode(src: &[u8], prior: &Prior) -> Result<Vec<u8>, &'static str> {
    let format = match src.get(..4) {
        Some(b"BL01") => Format::First,
        Some(b"BL02") => Format::Compact,
        Some(b"BL03") => Format::History,
        _ => return Err("Unsupported model"),
    };
    let (mut size, mut p, mut shift) = (0usize, 4, 0);
    loop {
        let b = *src.get(p).ok_or("Truncated model")? as usize;
        p += 1;
        size |= (b & 127) << shift;
        shift += 7;
        if b < 128 { break; }
        if shift > 21 { return Err("Invalid model size"); }
    }
    // Repetitive models reach a ratio of a few hundred. A damaged size must
    // not reserve much memory.
    if size > (1024 * src.len()).min(16 << 20) { return Err("Invalid model size"); }
    let payload = &src[p..];
    if payload.len() < 8 { return Err("Truncated model"); }
    let (body, sum) = if format != Format::First {
        payload.split_at(payload.len() - 4)
    } else {
        let (sum, body) = payload.split_at(4);
        (body, sum)
    };
    let mut models = prior.m.clone();
    let mut d = Dec::new(body, &mut models, &prior.map, &prior.rate);
    let mut stream = History::new(&mut d, format == Format::History);
    let raw = Solids::new(size).walk(&mut stream, &[], size)?;
    if raw.len() != size || !d.done() || format.checksum(prior, &raw) != sum { return Err("Damaged model"); }
    Ok(raw)
}
