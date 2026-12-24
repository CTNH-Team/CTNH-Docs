const {chromium}=require('playwright');
const {pathToFileURL}=require('node:url');
const path=require('node:path');
const assert=require('node:assert/strict');

(async()=>{
  const browser=await chromium.launch({channel:'chrome',args:['--enable-unsafe-swiftshader']});
  try{
    for(const [width,height] of [[1280,800],[390,844]]){
      const page=await browser.newPage({viewport:{width,height}});
      const errors=[];
      page.on('pageerror',e=>{errors.push(e.message);console.error(e.message)});
      await page.goto(pathToFileURL(path.join(__dirname,'exports/ctnh.html')).href);
      await page.waitForTimeout(1100);
      await page.screenshot({path:path.join(__dirname,`exports/check-${width}.png`)});
      assert.deepEqual(errors,[]);
      const pixels=()=>page.evaluate(()=>{
        const c=document.querySelector('#world'),gl=c.getContext('webgl2');
        const buf=new Uint8Array(c.width*c.height*4);
        gl.readPixels(0,0,c.width,c.height,gl.RGBA,gl.UNSIGNED_BYTE,buf);
        return buf.reduce((s,x)=>s+x,0);
      });
      const initial=await pixels();
      assert(initial>0);
      const start=await page.evaluate(()=>tick);
      await page.click('#play');await page.waitForTimeout(400);await page.click('#play');
      assert(await page.evaluate(()=>tick)>start);
      await page.click('#next');await page.waitForTimeout(150);
      await page.mouse.move(width*.6,height*.5);await page.mouse.down();
      await page.mouse.move(width*.8,height*.56);await page.mouse.up();
      await page.waitForTimeout(250);
      assert.notEqual(initial,await pixels());
      console.log(width,initial,await page.evaluate(()=>[tick,yaw,document.body.scrollWidth]));
      if(width>800){
        const result=await page.evaluate(()=>{
          const empty=[];
          for(const s of scenes){
            select(s);
            for(const t of [tick,Math.floor(s.duration/2),s.duration]){
              seek(t);draw();
              if(!meshes.some(m=>m.count))empty.push([s.title[0],t]);
            }
          }
          return {count:scenes.length,empty};
        });
        console.log(result);
        assert.deepEqual(result.empty,[]);
      }
      assert.deepEqual(errors,[]);
      await page.close();
    }
  }finally{await browser.close()}
})().catch(e=>{console.error(e);process.exitCode=1});
