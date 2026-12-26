import {removeBackground} from '@imgly/background-removal-node'; import fs from 'fs';
for(const f of process.argv.slice(2)){const b=await removeBackground('file://'+process.cwd()+'/'+f+'.png',{model:'medium',output:{format:'image/png'}});fs.writeFileSync(f+'-o.png',Buffer.from(await b.arrayBuffer()));console.log(f)}
