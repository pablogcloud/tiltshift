import {build} from 'esbuild';
import {spawn} from 'node:child_process';
import {driveGround} from './drive-ground.mjs';
import {cp,mkdir,readFile,rm,writeFile} from 'node:fs/promises';
import {gzipSync} from 'node:zlib';
import {decoderGzip} from './decoder-gzip.mjs';
import {windows} from './height-parts.mjs';
import {prepareDelivery} from './delivery.mjs';
import {mapNotices} from './notices.mjs';
import {checkInstalled} from './installed.mjs';
import {checkCities,worldCities} from '../site/ui/world-cities.js';

const common={bundle:true,minify:true,legalComments:'none',target:['safari17','chrome114','firefox117']};
const reviewOnly=process.argv.includes('--model-review');
const skipDelivery=process.argv.includes('--no-delivery')||!!process.env.TILTSHIFT_SKIP_DELIVERY;
const emitTypes=process.argv.includes('--types');
const out=reviewOnly?'.cache/model-review-site':'dist';

/** Emits declaration files in parallel with esbuild using an incremental cache. */
function runTypes(){
  return new Promise((resolve,reject)=>{
    const child=spawn(process.execPath,['node_modules/typescript/bin/tsc','--emitDeclarationOnly','--incremental','--tsBuildInfoFile','.cache/tsconfig.tsbuildinfo'],{stdio:'inherit'});
    child.on('error',reject);
    child.on('exit',code=>code===0?resolve():reject(Error('tsc exited with code '+code)));
  });
}

const [,catalogRaw,noticeRaw]=await Promise.all([
  checkInstalled(),
  readFile('tiles/catalog.json','utf8').catch(()=>'{"cities":[]}'),
  readFile('node_modules/earcut/LICENSE','utf8'),
]);
checkCities(worldCities,JSON.parse(catalogRaw).cities.map(c=>c.id));

if(reviewOnly)await rm(out,{recursive:true,force:true});
await mkdir(out,{recursive:true});

const typesTask=emitTypes?runTypes():Promise.resolve();
const worker=await build({...common,entryPoints:['src/worker.ts'],write:false,format:'iife'});
const code=worker.outputFiles[0].text;
const banner={js:'/*! Earcut\n'+noticeRaw.trim()+'\n*/'};
// The WebGPU renderer is a file of its own. Only a map that uses it loads it.
const gpu={name:'gpu',setup:b=>b.onResolve({filter:/^\.{1,2}\/gpu$/},()=>({path:'./webgpu.js',external:true}))};

const wasmBins=Promise.all(['mesh','models'].map(async name=>{
  const zipped=await decoderGzip(await readFile('wasm/'+name+'.wasm'));
  await writeFile(out+'/'+name+'.bin',zipped);
  return [name+'.bin',zipped];
}));
const instantBuild=build({...common,entryPoints:['src/instant.ts'],outdir:out+'/instant',external:['maplibre-gl'],format:'esm',splitting:true,
  chunkNames:'[name]',plugins:[{name:'gpu',setup:b=>b.onResolve({filter:/^\.{1,2}\/gpu$/},()=>({path:'../webgpu.js',external:true}))}],
  define:{__WORKER__:JSON.stringify(code)},banner});

const sdkTasks=[
  writeFile(out+'/worker.js',banner.js+'\n'+code),
  ...[['index','tiltshift'],['map','map'],['gpu/index','webgpu']].map(([entry,file])=>
    build({...common,entryPoints:['src/'+entry+'.ts'],outfile:out+'/'+file+'.js',external:['maplibre-gl'],format:'esm',plugins:[gpu],
      define:{__WORKER__:JSON.stringify(code)},banner})),
  Promise.all([wasmBins,instantBuild]).then(([bins])=>
    Promise.all(bins.map(([file,zipped])=>writeFile(out+'/instant/'+file,zipped)))),
];

// The model cameras use the SDK above. Gallery checks can read the
// freshly generated license records directly from the working tree.
if(reviewOnly){
  await Promise.all([
    ...sdkTasks,
    cp('site/render.html',out+'/render.html'),
    mapNotices().then(text=>writeFile(out+'/maplibre-license.txt',text)),
    ...['.mjs','-worker.mjs','-shared.mjs','.css'].map(ext=>{
      const name='maplibre-gl'+ext;
      return cp('node_modules/maplibre-gl/dist/'+name,out+'/'+name);
    }),
    cp('vendor/maplibre-webgpu/bundle',out+'/maplibre-webgpu',{recursive:true}),
    typesTask,
  ]);
  process.exit(0);
}

const siteCopy=cp('site','dist',{recursive:true});
const hostBuild=build({...common,entryPoints:['site/ui/host.js'],write:false,supported:{'inline-script':true}});

await Promise.all([
  ...sdkTasks,
  // The small route entry must work without a map library or a worker.
  build({...common,entryPoints:['src/route.ts'],outfile:'dist/route.js',format:'esm'}),
  // Only the demo includes the Fifth Avenue sample geography.
  driveGround().then(g=>writeFile('dist/drive-route.js',`export {RouteCamera,routeProjector} from './route.js';\nexport const ground=${JSON.stringify(g)};`)),
  ...['.mjs','-worker.mjs','-shared.mjs','.css'].map(ext=>{
    const file='maplibre-gl'+ext;
    return cp('node_modules/maplibre-gl/dist/'+file,'dist/'+file);
  }),
  mapNotices().then(text=>writeFile('dist/maplibre-license.txt',text)),
  cp('vendor/maplibre-webgpu/bundle','dist/maplibre-webgpu',{recursive:true}).then(()=>Promise.all([
    cp('vendor/maplibre-webgpu/README.md','dist/maplibre-webgpu/README.md'),
    // The WebGPU build bundles the same packages under the same license texts.
    mapNotices('vendor/maplibre-webgpu/LICENSE.txt').then(text=>writeFile('dist/maplibre-webgpu/LICENSE.txt',text)),
  ])),
  // Tasks that overwrite or read files copied from site/.
  siteCopy.then(async()=>{
    const [home,look,html,pin,license,css,page,explorer,replay]=await Promise.all([
      readFile('site/home/index.html','utf8'),
      readFile('site/home/home.css','utf8'),
      readFile('site/navigation.html','utf8'),
      readFile('tiles.json','utf8').then(JSON.parse),
      Promise.all(['LICENSE','NOTICE.md'].map(file=>readFile(file,'utf8'))).then(parts=>parts.join('\n')),
      readFile('site/explore.css','utf8'),
      readFile('site/map.html','utf8'),
      windows().then(w=>build({...common,entryPoints:['site/explore.js'],format:'iife',write:false,
        // A trial land cover server, such as a local hosting/cover.
        define:{__TERRAIN__:JSON.stringify(w),__COVER__:JSON.stringify(process.env.TILTSHIFT_COVER||true)},external:['./instant/*','maplibre-gl'],supported:{'inline-script':true}})),
      // Deliver the first map in the HTML response. Both 3D imports stay lazy.
      // esbuild escapes script-closing tags, including ones in survey labels.
      build({...common,entryPoints:['dist/replay.js'],write:false,format:'esm',
        external:['@tiltshift-maps/sdk','maplibre-gl'],supported:{'inline-script':true}}),
    ]);
    const link='<link rel="stylesheet" href="/home/home.css">';
    if(!home.includes(link)||/<\/style/i.test(look))throw Error('Invalid landing page');
    const tag='<script type="module" src="./replay.js"></script>';
    if(!html.includes(tag))throw Error('Missing navigation entry');
    const sheet='<link rel="stylesheet" href="/explore.css">';
    const open='<script type="module" src="explore.js"></script>';
    if(!page.includes(sheet)||!page.includes(open)||/<\/style/i.test(css))throw Error('Invalid explorer entry');
    const release={tiles:new URL('p/'+pin.id+'/',pin.url).href};
    await Promise.all([
      writeFile('dist/index.html',home.replace(link,()=>'<style>'+look+'</style>')),
      writeFile('dist/navigation.html',html.replace(tag,()=>'<script type="module">'+replay.outputFiles[0].text+'</script>')),
      writeFile('dist/home/sdk/release.js','export const release='+JSON.stringify(release)+';\n'),
      writeFile('dist/home/sdk/license.txt',license),
      writeFile('dist/map.html',page.replace(sheet,()=>'<style>'+css+'</style>').replace(open,()=>'<script>'+explorer.outputFiles[0].text+'</script>')),
    ]);
    // Each page picks its MapLibre build before the modules load. Inline, so
    // that a slow link does not wait for one more file.
    const host=await hostBuild;
    await Promise.all(['map','navigation','speed','world'].map(async name=>{
      const file='dist/'+name+'.html',doc=await readFile(file,'utf8');
      const hostTag=/<script src="\.\/ui\/host\.js"( data-preload)?><\/script>/;
      if(!hostTag.test(doc))throw Error('Missing host choice in '+name);
      await writeFile(file,doc.replace(hostTag,(_,preload='')=>'<script'+preload+'>'+host.outputFiles[0].text+'</script>'));
    }));
  }),
]);

await Promise.all([
  skipDelivery?Promise.resolve():prepareDelivery(),
  typesTask,
]);
const bytes=await readFile('dist/tiltshift.js');
console.log(`Tiltshift ${bytes.length} B · ${gzipSync(bytes).length} B gzip (TypeScript decoder included)`);
