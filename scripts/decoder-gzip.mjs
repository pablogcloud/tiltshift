import {buffer} from 'node:stream/consumers';
import {constants,createGzip} from 'node:zlib';

// Our two modules end with large data sections containing static tables.
// Walk the standard section headers in the already built Wasm file.
// Only use this as a compression hint. No Wasm bytes are rewritten.
function dataOffset(bytes){
  let offset=8; // Magic and version
  while(offset<bytes.length){
    const start=offset;
    if(bytes[offset++]===11)return start;
    let size=0;
    for(let shift=0;shift<=28;shift+=7){
      const b=bytes[offset++];
      size+=(b&127)*2**shift;
      if(b<128)break;
    }
    offset+=size;
  }
  return bytes.length;
}

/** Keep one gzip member for hosts that don't serve Brotli. */
export async function decoderGzip(bytes){
  const gzip=createGzip({level:8,memLevel:9});
  const result=buffer(gzip);
  const at=dataOffset(bytes);
  if(at<bytes.length){
    // Instructions and the two halves of the tables have different symbol
    // frequencies. Start new deflate blocks, keeping the match history.
    const middle=at+Math.floor((bytes.length-at)/2);
    gzip.write(bytes.subarray(0,at));
    gzip.flush(constants.Z_BLOCK);
    gzip.write(bytes.subarray(at,middle));
    gzip.flush(constants.Z_BLOCK);
    gzip.end(bytes.subarray(middle));
  }else gzip.end(bytes);
  return result;
}
