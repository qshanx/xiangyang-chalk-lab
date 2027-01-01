const fs=require('fs'),path=require('path'),{pathToFileURL}=require('url'),{spawn}=require('child_process'),{once}=require('events')
const [home,out,count,mode]=process.argv.slice(2),{chromium}=require(path.join(home,'node_modules/playwright'))
let browser,encoder
;(async()=>{
 const opts=process.env.CHALK_CHROME?{executablePath:process.env.CHALK_CHROME}:fs.existsSync('/Applications/Google Chrome.app')?{channel:'chrome'}:{}
 browser=await chromium.launch(opts)
 const page=await browser.newPage({viewport:{width:1440,height:1080}})
 let error;page.on('pageerror',e=>error=e)
 await page.goto(pathToFileURL(path.join(out,'lesson.html')).href+'?render')
 await page.evaluate(()=>document.fonts.ready)
 if(error)throw error
 const snapshots=await page.evaluate(()=>[0,...starts.slice(1).map(s=>Math.floor((s-.35)*30))])
 if(mode==='film'){
 encoder=spawn('ffmpeg',['-y','-v','error','-framerate','30','-f','image2pipe','-vcodec','mjpeg','-i','-','-i','voice.mp3','-c:v','libx264','-preset','veryfast','-crf','15','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-movflags','+faststart','render.mp4'],{cwd:out,stdio:['pipe','inherit','inherit']})
 }
 for(let i of mode==='film'?Array.from({length:+count},(_,i)=>i):snapshots){
  let buf=Buffer.from(await page.evaluate(i=>{draw(i/30);return cv.toDataURL('image/jpeg',.95).split(',')[1]},i),'base64')
  if(snapshots.includes(i))fs.writeFileSync(path.join(out,'step-'+snapshots.indexOf(i)+'.jpg'),buf)
  if(encoder&&!encoder.stdin.write(buf))await once(encoder.stdin,'drain')
 }
 if(encoder){let done=once(encoder,'exit');encoder.stdin.end();if((await done)[0])throw Error('ffmpeg failed')}
 await page.goto(pathToFileURL(path.join(out,'lesson.html')).href)
 await page.mouse.click(450,521);await page.waitForFunction(()=>t>2.55)
 if(!await page.evaluate(()=>!audio.paused&&audio.currentTime>0))throw Error('Playback failed')
 await page.mouse.click(723,980);await page.waitForTimeout(350)
 if(!await page.evaluate(()=>phase===5))throw Error('Seek failed')
 await page.mouse.click(110,980)
 if(!await page.evaluate(()=>audio.paused))throw Error('Pause failed')
 if(error)throw error
 console.log('Playback, seek, pause OK')
})().catch(e=>{console.error(e);encoder?.kill();process.exitCode=1}).finally(async()=>{await browser?.close();process.exit(process.exitCode||0)})
