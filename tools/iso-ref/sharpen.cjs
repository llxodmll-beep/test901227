// 작은 그림의 화질 올리기(4배). 준비: 임시 폴더에서 npm i @upscalerjs/esrgan-thick @tensorflow/tfjs@4 @tensorflow/tfjs-backend-wasm@4 → 이 파일을 그 폴더에 복사해 recrop.py 가 부른다
const tf=require('@tensorflow/tfjs'); const wasm=require('@tensorflow/tfjs-backend-wasm'); const fs=require('fs'),path=require('path');
const def=require('@upscalerjs/esrgan-thick/4x'); const d=def.default||def;
(async()=>{ wasm.setWasmPaths(path.join(__dirname,'node_modules/@tensorflow/tfjs-backend-wasm/dist/')+''); wasm.setThreadsCount&&wasm.setThreadsCount(4); await tf.setBackend('wasm'); await tf.ready();
 d.setup&&d.setup(tf); const dir='node_modules/@upscalerjs/esrgan-thick/models/x4/'; const j=JSON.parse(fs.readFileSync(dir+'model.json')); const w=Buffer.concat(j.weightsManifest.flatMap(m=>m.paths).map(p=>fs.readFileSync(dir+p)));
 const m=await tf.loadLayersModel(tf.io.fromMemory({modelTopology:j.modelTopology,weightSpecs:j.weightsManifest.flatMap(x=>x.weights),weightData:w.buffer.slice(w.byteOffset,w.byteOffset+w.length)}));
 const T=64,P=8; for(const f of process.argv.slice(2)){ const [n,W,H]=f.split(':'); const w0=+W,h0=+H; const px=fs.readFileSync(`io/${n}.rgb`); const x=tf.tensor3d(Float32Array.from(px,v=>v/255),[h0,w0,3]); const out=Buffer.alloc(w0*h0*48); const t0=Date.now();
  for(let y=0;y<h0;y+=T)for(let xx=0;xx<w0;xx+=T){ const a=Math.max(0,y-P),b=Math.max(0,xx-P),c=Math.min(h0,y+T+P),e=Math.min(w0,xx+T+P); const r=tf.tidy(()=>m.predict(x.slice([a,b,0],[c-a,e-b,3]).expandDims(0)).squeeze().clipByValue(0,1).mul(255).round()); const q=await r.data(); r.dispose(); const rw=(e-b)*4; const hh=Math.min(T,h0-y)*4,ww=Math.min(T,w0-xx)*4,oy=(y-a)*4,ox=(xx-b)*4;
   for(let i=0;i<hh;i++)for(let k=0;k<ww;k++)for(let z=0;z<3;z++)out[((y*4+i)*w0*4+xx*4+k)*3+z]=q[((oy+i)*rw+ox+k)*3+z]; }
  fs.writeFileSync(`io/${n}.out`,out); x.dispose(); console.log(n,w0,h0,((Date.now()-t0)/1000).toFixed(1)+'s'); } })().catch(e=>{console.error(e);process.exit(1)});
