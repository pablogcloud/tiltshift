//! Pack a landmark file for BL01, BL02 or BL03.
use crate::history::History;
use crate::packed_models::Format;
use crate::packed::Prior;
use crate::rans::enc::Enc;
use crate::solid::Solids;

/// The packed file, and the context and symbol of every choice if asked.
pub fn encode(raw: &[u8], prior: &Prior, log: bool) -> Result<(Vec<u8>, Vec<(u16, u8)>), &'static str> {
    write(raw, prior, log, Format::First)
}

pub fn compact(raw: &[u8], prior: &Prior) -> Result<Vec<u8>, &'static str> {
    write(raw, prior, false, Format::Compact).map(|r| r.0)
}

pub fn history(raw: &[u8], prior: &Prior) -> Result<Vec<u8>, &'static str> {
    write(raw, prior, false, Format::History).map(|r| r.0)
}

fn write(raw: &[u8], prior: &Prior, log: bool, format: Format) -> Result<(Vec<u8>, Vec<(u16, u8)>), &'static str> {
    let mut m = prior.m.clone();
    let mut e = Enc { ops: Vec::with_capacity(raw.len() / 2), m: &mut m, map: &prior.map, rate: &prior.rate, log: log.then(Vec::new) };
    let compact = format != Format::First;
    let mut stream = History::new(&mut e, format == Format::History);
    Solids::new(raw.len()).optimize(compact && raw.len() >= 16 * 1024).walk(&mut stream, raw, raw.len())?;
    let mut out = match format {
        Format::First => b"BL01",
        Format::Compact => b"BL02",
        Format::History => b"BL03",
    }.to_vec();
    let mut n = raw.len();
    while n > 127 { out.push(n as u8 | 128); n >>= 7; }
    out.push(n as u8);
    let crc = format.checksum(prior, raw);
    if !compact { out.extend(crc); }
    let log = e.log.take().unwrap_or_default();
    out.extend(e.finish());
    if compact { out.extend(crc); }
    Ok((out, log))
}
