import assert from 'node:assert/strict';
import test from 'node:test';
import {runInNewContext} from 'node:vm';
import {build} from 'esbuild';
import {studio} from './website/studio.mjs';

test('portrait lighting applies to the current map shaders in both portrait modes', async () => {
  const bundle = await build({entryPoints: ['src/gl/shaders.ts'], bundle: true, format: 'esm', write: false});
  const {fragment, specialized, post} = await import('data:text/javascript;base64,' + Buffer.from(bundle.outputFiles[0].contents).toString('base64'));
  for (const scene of [false, true]) {
    class WebGL2RenderingContext {
      shaderSource(shader, source) { return source; }
    }
    class HTMLCanvasElement {}
    runInNewContext('(' + studio.toString() + ')(options)', {
      WebGL2RenderingContext, HTMLCanvasElement, options: {scene, x: 0, y: 0, near: 1, far: 2}
    });
    const gl = new WebGL2RenderingContext();
    for (const source of [fragment, specialized(0), specialized(1)]) {
      const result = gl.shaderSource(null, source);
      assert.match(result, /vec3 flank=/);
      assert.equal(result.includes('color=surface; return;'), !scene);
    }
    assert.equal(gl.shaderSource(null, post).includes('color=vec4(raw,max(a,'), !scene);
  }
});
