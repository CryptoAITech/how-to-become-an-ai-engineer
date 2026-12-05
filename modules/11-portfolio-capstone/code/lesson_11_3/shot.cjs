const p=require('puppeteer-core');
(async()=>{const b=await p.launch({executablePath:'/usr/bin/google-chrome',headless:'new',args:['--no-sandbox']});const pg=await b.newPage();
await pg.setViewport({width:1100,height:680,deviceScaleFactor:1.5});await pg.goto('file://'+process.argv[2]);await pg.screenshot({path:process.argv[3],fullPage:true});await b.close();})();
