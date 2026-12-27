//! Predict recurring sequences of landmark instructions without relying on
//! recipe names or on another file. The context and the preceding six symbols
//! select a guess. Only its weight depends on how often it has been right.
use crate::pair::Pair;
use crate::rans::{Cdf, Dec, Io, TARGET};
#[cfg(feature = "enc")]
use crate::rans::{adapt, enc::Enc};
use crate::solid::family;
use alloc::{vec, vec::Vec};

const SLOTS: usize = 1 << 13;
const FAMILIES: usize = 7;
const LEVELS: usize = 10;

pub(crate) struct History<'a, T> {
    inner: &'a mut T,
    table: Vec<u32>,
    recent: [u32; FAMILIES],
    runs: [u16; FAMILIES],
    weights: [[u16; LEVELS]; FAMILIES],
}

impl<'a, T> History<'a, T> {
    pub fn new(inner: &'a mut T, enabled: bool) -> Self {
        Self {
            inner,
            table: if enabled { vec![0; SLOTS] } else { Vec::new() },
            recent: [0; FAMILIES],
            runs: [0; FAMILIES],
            weights: [[1638; LEVELS]; FAMILIES],
        }
    }
}

/// Return both the symbol and its frequency in the blended distribution.
pub(crate) trait Predict: Pair {
    fn slot(&self, context: usize) -> u32;
    fn predict<const TWO: bool>(&mut self, a: usize, b: usize, s: usize, weight: i16, guess: usize) -> (usize, u32);
}

impl<T: Predict> History<'_, T> {
    // One shared function for single contexts and one for paired contexts.
    #[inline(never)]
    fn symbol<const TWO: bool>(&mut self, a: usize, b: usize, s: usize) -> usize {
        let group = family(b);
        if self.table.is_empty() || group >= FAMILIES {
            return if TWO { self.inner.pair(a, b, s) } else { self.inner.sym(b, s) };
        }
        let previous = self.recent[group];
        let context = (self.inner.slot(b) + 1).wrapping_mul(0x45d9f3b);
        let key = (previous ^ context).wrapping_mul(0x9e3779b1);
        // Top 13 bits select a slot. The next 15 guard against collisions.
        // A collision can only change the prediction. The stream still codes
        // the real symbol and the complete file has its own checksum.
        let entry = &mut self.table[(key >> 19) as usize];
        let hit = *entry != 0 && (*entry ^ key) >> 4 == 0;
        let guess = (*entry & 15) as usize;
        let run = &mut self.runs[group];
        let level = (16 - run.leading_zeros()).min(9) as usize;
        let w = &mut self.weights[group][level];
        let (s, frequency) = self.inner.predict::<TWO>(a, b, s, if hit { *w as i16 } else { 0 }, guess);
        if hit {
            // A correct, surprising symbol earns more weight. Fade a missed
            // prediction by one eighth. Keep at least 2% for each side.
            let step = if s == guess { ((32768 - frequency) >> 1) as i32 } else { -(*w as i32) };
            *w = (*w as i32 + (step >> 3)).clamp(655, 32112) as u16;
        }
        *run = if hit && s == guess { run.wrapping_add(1) } else { 0 };
        *entry = (key & !15) | s as u32;
        self.recent[group] = ((previous << 4) | s as u32) & 0x00ff_ffff;
        s
    }
}
impl<T: Predict> Io for History<'_, T> {
    const DEC: bool = T::DEC;
    fn sym(&mut self, c: usize, s: usize) -> usize { self.symbol::<false>(c, c, s) }
    fn raw(&mut self, n: u32, s: u32) -> u32 { self.inner.raw(n, s) }
    #[cfg(feature = "enc")]
    fn models(&self) -> (&[Cdf], &[u16]) { self.inner.models() }
}
impl<T: Predict> Pair for History<'_, T> {
    fn pair(&mut self, a: usize, b: usize, s: usize) -> usize { self.symbol::<true>(a, b, s) }
}

/// The same rounded Q15 interpolation as i16x8.q15mulr_sat_s. Mixing
/// strictly increasing distributions leaves every instruction available.
#[inline(always)]
fn boundary<const TWO: bool>(a: &Cdf, b: &Cdf, target: &Cdf, w: i16, i: usize) -> u32 {
    if i == 16 { return 32768; }
    let x = if TWO { (a[i] >> 1) + (b[i] >> 1) } else { b[i] } as i32;
    (x + (((target[i] as i32 - x) * w as i32 + 16384) >> 15)) as u32
}

impl Predict for Dec<'_> {
    fn slot(&self, c: usize) -> u32 { self.map[c] as u32 }

    #[inline(always)]
    fn predict<const TWO: bool>(&mut self, a: usize, b: usize, _: usize, w: i16, guess: usize) -> (usize, u32) {
        let (a, b) = (self.map[a] as usize, self.map[b] as usize);
        let r = self.x & 32767;
        let at = |i| boundary::<TWO>(&self.m[a], &self.m[b], &TARGET[guess], w, i);
        let (s, lo, hi);
        #[cfg(target_feature = "simd128")]
        // SAFETY: each Cdf holds exactly 16 signed 16-bit values. Unaligned
        // loads and stores cover its two complete halves. All indices into
        // tables and targets are checked before forming pointers.
        unsafe {
            use core::arch::wasm32::*;
            let load = |m: &Cdf| {
                let p = m.as_ptr().cast::<v128>();
                (v128_load(p), v128_load(p.add(1)))
            };
            let ((a0, a1), (b0, b1)) = (load(&self.m[a]), load(&self.m[b]));
            let (g0, g1) = load(&TARGET[guess]);
            let blend = |x, y, g| {
                let v = if TWO { i16x8_add(i16x8_shr(x, 1), i16x8_shr(y, 1)) } else { y };
                i16x8_add(v, i16x8_q15mulr_sat(i16x8_sub(g, v), i16x8_splat(w)))
            };
            let q = i16x8_splat(r as i16);
            let k = i16x8_bitmask(i16x8_le(blend(a0, b0, g0), q)) as u32
                | (i16x8_bitmask(i16x8_le(blend(a1, b1, g1), q)) as u32) << 8;
            s = 31 - k.leading_zeros() as usize;
            lo = at(s);
            hi = at(s + 1);
            let (t0, t1) = load(&TARGET[s]);
            // The same underlying context can occur on both sides.
            for c in [a, b] {
                let rate = self.rate[c] as u32;
                let (v0, v1) = load(&self.m[c]);
                let p = self.m[c].as_mut_ptr().cast::<v128>();
                v128_store(p, i16x8_add(v0, i16x8_shr(i16x8_sub(t0, v0), rate)));
                v128_store(p.add(1), i16x8_add(v1, i16x8_shr(i16x8_sub(t1, v1), rate)));
                if !TWO { break; }
            }
        }
        #[cfg(not(target_feature = "simd128"))]
        {
            s = (1..16).take_while(|&i| at(i) <= r).count();
            lo = at(s);
            hi = at(s + 1);
            if TWO { adapt(&mut self.m[a], s, self.rate[a]); }
            adapt(&mut self.m[b], s, self.rate[b]);
        }
        self.fill((hi - lo) * (self.x >> 15) + r - lo);
        (s, hi - lo)
    }
}

#[cfg(feature = "enc")]
impl Predict for Enc<'_> {
    fn slot(&self, c: usize) -> u32 { self.map[c] as u32 }

    #[inline(always)]
    fn predict<const TWO: bool>(&mut self, a: usize, b: usize, s: usize, w: i16, guess: usize) -> (usize, u32) {
        let (a, b) = (self.map[a] as usize, self.map[b] as usize);
        let at = |i| boundary::<TWO>(&self.m[a], &self.m[b], &TARGET[guess], w, i);
        let (lo, hi) = (at(s), at(s + 1));
        self.ops.push((lo as u16, (hi - lo) as u16));
        if TWO { adapt(&mut self.m[a], s, self.rate[a]); }
        adapt(&mut self.m[b], s, self.rate[b]);
        (s, hi - lo)
    }
}

#[cfg(test)]
mod tests {
    use super::*;
    use crate::packed_models::prior;

    #[test]
    fn every_interval_remains_nonempty() {
        let m = prior().unwrap().m;
        for (i, a) in m.iter().enumerate() {
            let b = &m[(i + 1) % m.len()];
            for guess in &TARGET {
                for w in [0, 655, 1638, 16384, 32112] {
                    for c in [false, true] {
                        let edge = |s| if c { boundary::<true>(a, b, guess, w, s) }
                            else { boundary::<false>(a, b, guess, w, s) };
                        assert_eq!(edge(0), 0);
                        assert_eq!(edge(16), 32768);
                        for s in 0..16 { assert!(edge(s + 1) > edge(s)); }
                    }
                }
            }
        }
    }

    #[test]
    fn long_patterns_and_aliased_contexts_round_trip() {
        let prior = prior().unwrap();
        let contexts: Vec<_> = (0..prior.map.len()).filter(|&i| family(i) < FAMILIES).collect();
        let mut m = prior.m.clone();
        let mut e = Enc { ops: Vec::new(), m: &mut m, map: &prior.map, rate: &prior.rate, log: None };
        fn walk<I: Pair>(stream: &mut I, contexts: &[usize]) {
            for i in 0..80000 {
                // Keep the run across the 16-bit counter wrap, then change
                // every field. A pair can share the same adaptive model.
                let (a, b, s) = if i < 70000 { (contexts[0], contexts[0], i % 2) } else {
                    (contexts[i % contexts.len()], contexts[7 * i % contexts.len()], i % 16)
                };
                let want = if I::DEC { 0 } else { s };
                assert_eq!(stream.pair(a, b, want), s);
                assert_eq!(stream.sym(b, want), s);
            }
        }
        walk(&mut History::new(&mut e, true), &contexts);
        let src = e.finish();
        let mut decoded = prior.m.clone();
        let mut d = Dec::new(&src, &mut decoded, &prior.map, &prior.rate);
        walk(&mut History::new(&mut d, true), &contexts);
        assert!(d.done());
        assert_eq!(decoded, m);
    }
}
