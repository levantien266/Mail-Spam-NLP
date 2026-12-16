'use strict';
const $ = id=>document.getElementById(id);
const {summary:report,cv,samples}=JSON.parse($('report').textContent);
const icons={
 scan:'M4 8V5a1 1 0 0 1 1-1h3m8 0h3a1 1 0 0 1 1 1v3M4 16v3a1 1 0 0 0 1 1h3m8 0h3a1 1 0 0 0 1-1v-3M3 12h18M8 8h8m-8 8h5',
 chart:'M4 20V4m0 16h17M9 16v-5m5 5V5m5 11V8',db:'M4 6c0-4 16-4 16 0s-16 4-16 0v12c0 4 16 4 16 0V6M4 12c0 4 16 4 16 0',
 mail:'M4 5h16a2 2 0 0 1 2 2v10a2 2 0 0 1-2 2H4a2 2 0 0 1-2-2V7a2 2 0 0 1 2-2ZM3 7l9 6 9-6',
 book:'m2 9 10-5 10 5-10 5zM6 11v5q6 5 12 0v-5m4-2v7',gift:'M3 9h18v4H3zM5 13v8h14v-8M12 9v12m0-12c-1-9-10-5-6-1q1 1 6 1c1-9 10-5 6-1q-1 1-6 1',
 calendar:'M5 5h14a2 2 0 0 1 2 2v12a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V7a2 2 0 0 1 2-2ZM8 3v4m8-4v4M3 10h18M8 15h3',
 tag:'M3 4h9l9 9-8 8-10-10zM8 8h.1',type:'M4 8V5h16v3M12 5v14M8 19h8',
 globe:'M22 12A10 10 0 1 1 2 12a10 10 0 1 1 20 0ZM2 12h20M12 2q-9 10 0 20 9-10 0-20',
 down:'m6 9 6 6 6-6',right:'M4 12h16m-6-6 6 6-6 6',erase:'M3 6h18M9 6V3h6v3M5 6l1 14h12l1-14m-9 4v6m4-6v6',
 lock:'M5 10h14a1 1 0 0 1 1 1v9a1 1 0 0 1-1 1H5a1 1 0 0 1-1-1v-9a1 1 0 0 1 1-1ZM8 10V7a4 4 0 0 1 8 0v3M12 14v3',
 info:'M22 12A10 10 0 1 1 2 12a10 10 0 1 1 20 0ZM12 11v6m0-10v.2',
 translate:'M2 6h12M8 3v3m3 0Q11 14 3 18M5 9l6 7m1 5 5-12 5 12m-8-4h6',
 verdict:'M12 2 3 6v5q0 7 9 11 9-4 9-11V6L12 2ZM8 12l3 3 5-6',
 spark:'M13 3q0 9 8 10-8 0-8 9 0-9-9-9 9-1 9-10ZM5 2v6M2 5h6',
 download:'M12 3v12m-5-5 5 5 5-5M4 15v5h16v-5',check:'m4 12 5 5L20 6',back:'M20 12H4l6 6m-6-6 6-6',
};
function icon(name){return `<svg class="ico" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-linejoin="round" stroke-linecap="round" aria-hidden="true"><path d="${icons[name]}"/></svg>`}
const logo=`<svg viewBox="0 0 44 44" aria-hidden="true"><rect width="44" height="44" rx="13" fill="#2559e8"/><path d="M7.5 13 22 22l14.5-9v16.5A2.5 2.5 0 0 1 34 32H10a2.5 2.5 0 0 1-2.5-2.5Z" fill="#bfd5ff"/><path d="M8.3 31 21 21h2l12.8 10-1.8 1H10z" fill="white"/><path d="M9 11.3H35L22 19.5Z" fill="#fff"/><circle cx="34.5" cy="30.5" r="7" fill="#24c99f" stroke="#2559e8" stroke-width="2.6"/><path d="m32 30.5 1.6 1.5 3-3" fill="none" stroke="#fff" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>`;
function art(spam){return `<svg class="art" viewBox="0 0 166 134" aria-hidden="true">
 <defs><linearGradient id="face" x1="0" x2="1" y2="1"><stop stop-color="#fff"/><stop offset="1" stop-color="var(--tint)"/></linearGradient>
 <linearGradient id="seal" x2=".65" y2="1"><stop stop-color="var(--shade)"/><stop offset="1" stop-color="var(--status)"/></linearGradient>
 <filter id="shadow" x="-40%" width="180%" y="-60%" height="250%"><feDropShadow dx="1" dy="5" stdDeviation="5" flood-color="var(--status)" flood-opacity=".22"/></filter></defs>
 <g fill="none" stroke="var(--shade)" stroke-width="2" stroke-linecap="round"><path d="M28 39h10m-5-5v10m100-17h12m-6-6v12M20 86h7m-3-4v8"/><circle cx="113" cy="13" r="2"/></g>
 <g filter="url(#shadow)" transform="rotate(-10 83 70)">
 <rect x="36" y="47" width="95" height="61" rx="9" fill="var(--shade)"/><path d="M38 51 78 18q5-4 11 0l40 33-45 38Z" fill="var(--shade)"/>
 <rect x="47" y="29" width="73" height="63" rx="6" fill="#fff"/><g stroke-width="4" stroke-linecap="round"><path d="M58 41h23" stroke="var(--shade)"/><path d="M58 51h50M58 60h39" stroke="var(--tint)"/></g>
 <path d="M36 51 80 80h8l43-29v48q0 9-9 9H45q-9 0-9-9Z" fill="url(#face)"/>
 <path d="M36 101 77 74q7-4 14 0l39 28q-1 6-8 6H45q-7 0-9-7Z" fill="#ffffffc7"/></g>
 <g filter="url(#shadow)"><circle cx="124" cy="92" r="22" fill="url(#seal)" stroke="#fff" stroke-width="3.8"/>
 <path d="${spam?'M124 82v12m0 7v.5':'m115 92 6 6 12-13'}" fill="none" stroke="#fff" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/></g></svg>`}

Object.assign(icons,{
  stack:'m3 8 9-5 9 5-9 5zm0 4 9 5 9-5M3 16l9 5 9-5',
  close:'M6 6l12 12M6 18 18 6',refresh:'M3 11a9 9 0 1 1 2 7M3 4v7h7',
  edit:'m4 15 12-12 5 5-12 12-6 1ZM14 5l5 5', folder:'M3 7V5a1 1 0 0 1 1-1h5l3 3h8a1 1 0 0 1 1 1v10a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2ZM3 10h18',
  up:'M12 20V4m-7 7 7-7 7 7',filter:'M4 6h16M4 12h16M4 18h16M9 4v4m6 2v4m-8 2v4',
  arrow:'m9 6 6 6-6 6',dot:'M12 2v20M3 7h5M3 12h5m-5 5h5m8-10h5m-5 5h5m-5 5h5',
  pen:'M14 4H5a2 2 0 0 0-2 2v13a2 2 0 0 0 2 2h13a2 2 0 0 0 2-2v-9M10 11 19 2l3 3-9 9-4 1z'
});

// Bốn lựa chọn độc lập: ngôn ngữ giao diện, ngôn ngữ thư, tập dữ liệu, nguồn kiểm tra.
const blankMail=()=>({subject:'',body:'',lang:'auto',sample:null});
let ui='vi',page='check',view='test',source='test',benchmark='vi';
let mail=blankMail(),draft=null,undo=null;
let models=null,result=null,phase='loading',revision=0,edited=false,detailOpen=false;
const t=(vi,en)=>ui==='vi'?vi:en;
const fmt=(n,d=0)=>Number(n).toLocaleString(ui==='vi'?'vi-VN':'en-US',{minimumFractionDigits:d,maximumFractionDigits:d});
const pct=(n)=>fmt(n*100,2)+'%';
const signed=(n,d=3)=>(n>=0?'+':'−')+fmt(Math.abs(n),d);
const lname=l=>l==='vi'?t('Tiếng Việt','Vietnamese'):t('Tiếng Anh','English');
const ham=()=>t('Thư thường','Not spam'), junk=()=>t('Thư rác','Spam');
const esc=x=>String(x).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const on=x=>x?' class="on" aria-pressed="true"':' aria-pressed="false"';
const hasMail=()=>!!(mail.subject.trim()||mail.body.trim());
const shortcut=()=>/Mac|iPhone|iPad/.test(navigator.platform)?'⌘ Enter':'Ctrl + Enter';
const sampleName=s=>ui==='vi'?s.title:({university:'Class update',prize:'Prize notice',accents:'No accents'}[s.id]||s.title);
function seg(group,selected,values,name){
  return `<div class="switch" role="group" aria-label="${name}">${values.map(([k,label,title])=>`<button data-${group}="${k}"${on(k===selected)} ${title?`aria-label="${title}" title="${title}"`:''}>${label}</button>`).join('')}</div>`;
}
const langSeg=()=>`<div class="bench"><span>${t('Ngôn ngữ dữ liệu','Dataset language')}</span>${seg('bench',benchmark,[['vi',lname('vi')],['en',lname('en')]],t('Ngôn ngữ dữ liệu','Dataset language'))}</div>`;
const heading=(i,title,more='')=>`<div class="heading"><div><span class="tagicon">${icon(i)}</span><h2>${title}</h2></div>${more}</div>`;
const hero=(title,sub,side='')=>`<div class="hero"><div><h1 tabindex="-1">${title}</h1><p class="sub">${sub}</p></div>${side}</div>`;
function focusAt(el){if(el)el.focus({preventScroll:true})}
function goTo(el,block='start'){
  if (!el) return;
  const reduced=matchMedia('(prefers-reduced-motion:reduce)').matches;
  el.scrollIntoView({behavior:reduced?'instant':'smooth',block});
}
function shell(){
  const nav=[['check','mail',t('Kiểm tra email','Check email')],['results','chart',t('Thực nghiệm','Evaluation')],['data','db',t('Dữ liệu','Data')]];
  const interfaceName=t('Ngôn ngữ giao diện','Interface language');
  document.documentElement.lang=ui;
  document.title=nav.find(n=>n[0]===page)[2]+' · MailScope';
  $('header').innerHTML=`<button data-page="check" class="identity">${logo}MailScope</button>
  <nav class="nav" aria-label="${t('Điều hướng','Navigation')}">${nav.map(([key,i,label])=>`<button data-page="${key}" ${key===page?'class="on" aria-current="page"':''}>${icon(i)}${label}</button>`).join('')}</nav>
  <div class="options"><span>${icon('globe')}${t('Giao diện','Interface')}</span>${seg('ui',ui,[['vi','VI',t('Giao diện tiếng Việt','Vietnamese interface')],['en','EN',t('Giao diện tiếng Anh','English interface')]],interfaceName)}</div>`;
  $('footer').innerHTML=page==='check'?
    `<div class="footline"><p class="note">${icon('lock')}<span>${t('Nội dung email chỉ được xử lý trong trình duyệt của bạn.','Email text is processed only in your browser.')}</span></p>
    <button class="linkbtn" data-page="data">${t('Mô hình hoạt động thế nào?','How does the model work?')}${icon('right')}</button></div>`:
    `<div class="footline"><button class="linkbtn" data-page="check">${icon('back')}${t('Quay lại email','Back to email')}</button>
    <button class="linkbtn" data-page="${page==='data'?'results':'data'}">${page==='data'?t('Xem thực nghiệm','See evaluation'):t('Xem dữ liệu','Explore data')}${icon('right')}</button></div>`;
  if(page==='check') composer(); else if(page==='results')experiments(); else dataPage();
}

function openSamples(){
  const dialog=$('sampleDialog');
  dialog.innerHTML=`<div class="picker-title line"><h2 id="sampleTitle">${t('Chọn thư mẫu','Choose a sample')}</h2>
    <button id="dismiss" aria-label="${t('Đóng','Close')}" autofocus>${icon('close')}</button></div>
    <p>${t('Chọn một mẫu để thử. Bạn có thể quay lại thư đang soạn bất cứ lúc nào trong phiên này.','Choose a sample to fill the form. Your own draft stays separate.')}</p>
    ${['vi','en'].map(code=>`<h3>${lname(code)}</h3>${samples.filter(s=>s.lang===code).map(s=>`<button data-sample="${s.id}" class="example" aria-pressed="${mail.sample===s.id}">
        <span class="tagicon">${icon(s.icon)}</span><span><b>${esc(sampleName(s))}</b><small lang="${s.lang}">${esc(s.subject)}</small></span>${icon(mail.sample===s.id?'check':'arrow')}</button>`).join('')}`).join('')}`;
  $('dismiss').onclick=()=>dialog.close();
  dialog.showModal();
}
$('sampleDialog').addEventListener('click',e=>{
  if(e.target!==e.currentTarget)return;
  const rect=e.target.getBoundingClientRect();
  if(e.clientX<rect.left||e.clientX>rect.right||e.clientY<rect.top||e.clientY>rect.bottom)e.target.close();
});
function invalidate(wasEdit=false){
  ++revision;
  if(wasEdit&&(result||phase==='working'))edited=true;
  if(!wasEdit||!hasMail())edited=false;
  result=null;
  detailOpen=false;
  if(phase!=='fail')phase=models?'ready':'loading';
  $('live').textContent='';
}
function replaceMail(next){
  mail=next;
  invalidate();
  composer();
}
function loadSample(id){
  const s=samples.find(x=>x.id===id);
  if(!s)return;
  $('sampleDialog').close();
  if(!mail.sample)draft={...mail};
  replaceMail({subject:s.subject,body:s.body,lang:'auto',sample:id});
  focusAt($('analyze'));
  goTo($('compose'),'nearest');
}
function clearMail(){
  if(mail.sample){
    replaceMail(draft||blankMail());
    draft=null;
  }else if(undo){
    const prev=undo;
    undo=null;
    replaceMail(prev);
  }else{
    undo={...mail};
    replaceMail(blankMail());
  }
  focusAt($('subject'));
  goTo($('compose'),'nearest');
}
function composer(){
  const current=samples.find(s=>s.id===mail.sample);
  const language=`<div class="choose-lang"><label for="lang">${t('Ngôn ngữ email','Email language')}</label>
    <div class="control">${icon('translate')}<select id="lang">${['auto','vi','en'].map(l=>`<option value="${l}" ${l===mail.lang?'selected':''}>${l==='auto'?t('Tự nhận diện','Auto-detect'):lname(l)}</option>`).join('')}</select>${icon('down')}</div></div>`;
  $('main').innerHTML=hero(t('Phân loại email rác','Email spam classifier'),t('Hỗ trợ tiếng Việt có dấu, không dấu và tiếng Anh.','Check emails in English or Vietnamese, with or without accents.'))+`
  <div class="workspace">
  <section id="compose" aria-labelledby="composeLabel">
    <div class="stephead"><h2 id="composeLabel"><span class="number">1</span>${t('Nhập email','Enter email')}</h2>
    <button id="samples" aria-haspopup="dialog" aria-controls="sampleDialog" class="pick">${icon('stack')}${t('Thư mẫu','Samples')}${icon('down')}</button></div>
    ${current?`<div class="sample-note">${icon(current.icon)}<b>${t('Mẫu','Sample')} · ${esc(sampleName(current))}</b><button id="returnDraft">${icon('back')}${draft?.body||draft?.subject?t('Về bản nháp','Restore draft'):t('Nhập thư riêng','Use my email')}</button></div>`:''}
    <div class="field"><div class="textrow"><label for="subject">${t('Tiêu đề','Subject')} <span class="optional">${t('(không bắt buộc)','(optional)')}</span></label>
      <button id="clear" class="clear" ${current?'hidden':''}></button></div>
      <textarea rows="1" id="subject" maxlength="500" autocomplete="off" spellcheck="false" placeholder="${t('Nhập tiêu đề email','Enter a subject')}"></textarea></div>
    <div class="field grow">
      <div class="textrow"><label for="body">${t('Nội dung','Message')}</label><span class="tiny" id="size"></span></div>
      <textarea id="body" autocomplete="off" maxlength="20000" spellcheck="false" placeholder="${t('Dán nội dung email tại đây…','Paste the email text here…')}" aria-describedby="limit"></textarea>
      <small id="limit" class="limit" hidden></small>
    </div>
    <div class="actions">${language}
    <button id="analyze" class="primary" aria-keyshortcuts="Control+Enter Meta+Enter" aria-controls="prediction" title="${shortcut()}"></button></div>
  </section>
  <section id="prediction" class="prediction" tabindex="-1" aria-labelledby="predictionLabel"></section></div>`;
  for(const key of ['subject','body']){
    const el=$(key);
    el.value=mail[key];
    el.oninput=()=>{
      const previous=phase,wasReady=hasMail();
      mail[key]=el.value;
      if(!mail.sample)undo=null;
      invalidate(true);
      updateFields();
      if(previous!==phase||wasReady!==hasMail()) renderResult();
    };
  }
  $('lang').onchange=e=>{mail.lang=e.target.value; invalidate(true);renderResult()};
  $('samples').onclick=openSamples;
  $('clear').onclick=clearMail;
  if(current)$('returnDraft').onclick=clearMail;
  $('analyze').onclick=()=>run();
  updateFields();
  renderResult();
}
function resizeSubject(){
  const el=$('subject');if(!el)return;
  el.style.height='auto';el.style.height=Math.min(122,el.scrollHeight+2)+'px';
}
function updateFields(){
  resizeSubject();
  $('size').textContent=fmt(mail.body.length)+' / '+fmt(20000);
  $('clear').disabled=!undo&&!mail.subject&&!mail.body;
  $('clear').innerHTML=undo?icon('refresh')+t('Hoàn tác','Undo'):icon('erase')+t('Xóa thư','Clear email');
  const full=mail.body.length===20000||mail.subject.length===500;
  $('limit').hidden=!full;
  $('limit').textContent=full?t('Đã chạm giới hạn ký tự. Chỉ phần văn bản hiển thị được phân tích.','Character limit reached. Only the text in the form will be analyzed.'):'';
}
window.addEventListener('resize',resizeSubject);
document.fonts.ready.then(resizeSubject);
function showResult(){
  if(page!=='check'||$('sampleDialog').open)return;
  const narrow=matchMedia('(max-width:840px)').matches;
  if(narrow){
    focusAt($('prediction'));
    goTo($('prediction'));
  }else{
    const rect=$('prediction').getBoundingClientRect();
    if(rect.top<0||rect.top>window.innerHeight-230)goTo($('prediction'));
  }
}
async function run(){
  if(!models||!hasMail()||phase==='working'||$('sampleDialog').open)return;
  if(result){showResult();return}
  const id=++revision;
  phase='working';renderResult();
  try{
    const item=await MailEngine.predict(models,mail.subject,mail.body,mail.lang);
    if(id!==revision)return;
    result=item;edited=false;
    phase=item.label===null?'unknown':'done';
  }catch(e){
    if(id!==revision)return;
    phase='error';console.error(e);
  }
  renderResult();
  if(page==='check'){
    $('live').textContent=phase==='done'?t('Dự đoán','Prediction')+' · '+(result.label?junk():ham())+' · '+lname(result.lang):$('prediction').innerText;
    showResult();
  }
}


// Illustration for the waiting state. No external assets or requests.
const waitingArt=`<svg class="waiting-art" viewBox="0 0 310 190" fill="none" aria-hidden="true">
 <defs>
 <linearGradient id="envelope" x1="0" y1="0" x2="0.7" y2="1"><stop stop-color="#6898ff"/><stop offset="1" stop-color="#2b55db"/></linearGradient>
 <linearGradient id="fold" x1="0.8" y1="0" x2="0.3" y2="0.8"><stop stop-color="#f7faff"/><stop offset="1" stop-color="#b3cfff"/></linearGradient>
 <linearGradient id="base" x1=".5" y1="0" x2=".5" y2="1"><stop stop-color="white"/><stop offset="1" stop-color="#d6e4ff"/></linearGradient>
 <linearGradient id="glass" x1=".2" y1=".1" x2=".95" y2="1"><stop stop-color="#cfebff"/><stop offset=".65" stop-color="#f9fdff"/><stop offset="1" stop-color="#9bc2ff"/></linearGradient>
 <filter id="soft" x="-55%" y="-55%" width="210%" height="240%"><feDropShadow dx="0" dy="7" stdDeviation="6" flood-color="#365aca" flood-opacity=".18"/></filter>
 </defs>
 <ellipse cx="150" cy="164" rx="77" ry="7" fill="#557ed5" opacity=".085"/>
 <path d="M10 132q24-32 39-6c11 19-22 26-21 5 1-24 50-39 91-33M193 84c28-4 74-20 80-53" stroke="#a6bcf8" stroke-width="1.6" stroke-dasharray="4 6" stroke-linecap="round"/>
 <path d="m250 27 38-12-14 35-5-16-19-7Z" fill="#a6c5ff"/><path d="m269 34 19-19-27 16 8 3Z" fill="#719df4"/>
 <g stroke="#7da1fd" stroke-width="3" stroke-linecap="round"><path d="M54 58h14m-7-7v14M230 54h10m-5-5v10"/></g>
 <path d="M89 15q0 9 10 10-10 0-10 11-1-10-11-11 10-1 11-10Z" fill="#adc4f9"/>
 <g fill="#759ffc"><circle cx="257" cy="118" r="2.7"/><circle cx="52" cy="94" r="2.4"/><circle cx="201" cy="23" r="2"/></g>
 <g filter="url(#soft)" transform="rotate(-8 145 96)">
 <path d="M79 76q0-4 4-7l53-43q8-7 17 0l52 43q5 4 5 8v58q0 11-11 11H90q-11 0-11-11Z" fill="url(#envelope)"/>
 <rect x="96" y="42" width="97" height="84" rx="8" fill="white" stroke="#cadaff" stroke-width="1.3"/>
 <path d="M111 59h31" stroke="#4f80f6" stroke-width="6" stroke-linecap="round"/>
 <path d="M111 73h64M111 84h47M111 95h26" stroke="#cddfff" stroke-width="5" stroke-linecap="round"/>
 <path d="m79 73 60 38q6 4 12 0l59-38v62q0 11-11 11H90q-11 0-11-11Z" fill="url(#fold)" stroke="#b3cfff" stroke-width="1.3"/>
 <path d="m82 142 57-36q6-4 12 0l56 36q-3 5-10 5H91q-6 0-9-5Z" fill="url(#base)" stroke="#ebf4ff"/>
 </g>
 <g filter="url(#soft)">
 <path d="m209 136 25 26" stroke="#254bbd" stroke-width="14" stroke-linecap="round"/><path d="m210 132 27 27" stroke="#638aff" stroke-width="7" stroke-linecap="round"/>
 <circle cx="190" cy="115" r="33" fill="url(#glass)" stroke="white" stroke-width="10"/><circle cx="190" cy="115" r="33" stroke="url(#envelope)" stroke-width="7"/>
 <path d="M171 107q3-9 13-11" stroke="#fff" stroke-width="5" stroke-linecap="round"/>
 </g></svg>`;

function emptyResult(){
  const state={
    loading:[t('Đang tải mô hình…','Loading models…'),t('Mô hình được lưu trong tệp này.','The models are stored in this file.')],
    working:[t('Đang phân tích…','Analyzing…'),t('Đang xử lý nội dung trên thiết bị của bạn.','Processing the email on your device.')],
    unknown:[t('Chưa đủ dữ liệu','Not enough information'),t('Không có từ nào khớp với mô hình. Hãy thêm nội dung hoặc chọn lại ngôn ngữ email.','No words matched this model. Add more text or change the email language.')],
    fail:[t('Không tải được mô hình','Unable to load the model'),t('Mở tệp HTML bằng Chrome hoặc Edge bản mới rồi tải lại trang.','Open this file in a recent version of Chrome or Edge and reload.')],
    error:[t('Chưa phân tích được','Analysis failed'),t('Hãy mở tệp trong Chrome hoặc Edge, sau đó thử lại.','Open the local file in Chrome or Edge, then retry.')],
    ready:!hasMail()?[t('Kết quả sẽ hiện ở đây','Your result will appear here'),t('Dán email hoặc chọn một thư mẫu.','Paste an email or choose a sample to get started.')]:
      [edited?t('Email đã thay đổi','Your input changed'):t('Sẵn sàng phân loại','Ready to classify'),
       t('Bấm “Phân loại email” để xem dự đoán và những từ ảnh hưởng đến kết quả.','Select “Classify email” to see the prediction and which words influenced it.')]
  }[phase];
  return `<div class="waiting">${['fail','error','unknown'].includes(phase)?icon('info'):waitingArt}
    <h3>${state[0]}</h3><p>${state[1]}</p>
    ${phase==='ready'&&hasMail()?`<kbd>${shortcut()}</kbd>`:''}
    ${phase==='unknown'?`<button class="linkbtn" data-edit="true">${icon('edit')}${t('Bổ sung nội dung','Edit email')}</button>`:''}</div>`;
}
function displayTerm(term){
  const names={urltoken:t('[liên kết]','[link]'),mailtoken:t('[địa chỉ email]','[email address]'),numtoken:t('[số]','[number]')};
  return term.split(' ').map(w=>Object.hasOwn(names,w)?names[w]:w).join(' ');
}
function explain(r){
  const pos=50+Math.max(-49,Math.min(49,r.score*25));
  const compound=r.factors.reduce((acc,f)=>acc+f.v,0);
  const data=[
    [t('Mô hình','Model'),r.model],
    [t('Từ khớp sau xử lý','Processed words matched'),fmt(r.known)+' / '+fmt(r.size)],
    [t('Tổng đóng góp của các từ và cụm từ','All term contributions'),signed(compound,4)],
    [t('Hệ số chặn','Intercept'),signed(r.bias,4)],
    [t('Điểm quyết định','Decision score'),signed(r.score,4)]];
  return `<details id="explain" ${detailOpen?'open':''}><summary>${icon('filter')}${t('Chi tiết mô hình','Model details')}${icon('down')}</summary>
  <div id="details">
    <dl>${data.map(([a,b])=>`<div><dt>${a}</dt><dd>${b}</dd></div>`).join('')}</dl>
    <div class="range"><i class="${r.label?'hot':'cool'}" style="left:${pos}%"></i></div>
    <div class="range-labels"><span>−2 · ${ham()}</span><span>0</span><span>${junk()} · +2</span></div>
    <p>${t('Mô hình cộng đóng góp của tất cả đặc trưng TF-IDF với hệ số chặn. Điểm trên 0 cho nhãn thư rác. Điểm từ 0 trở xuống cho nhãn thư thường. Đây là điểm quyết định, không phải xác suất. Thang minh họa giới hạn từ −2 đến +2.','The model adds all TF-IDF contributions and the intercept. Positive scores mean spam, and zero or negative scores mean not spam. The score is not a probability. The scale is clipped to ±2.')}</p>
    <table><thead><tr><th>${t('Từ và cụm từ nổi bật','Leading terms')}</th><th>${t('Đóng góp','Contribution')}</th></tr></thead><tbody>
    ${r.factors.slice(0,5).map(f=>`<tr><td>${esc(displayTerm(f.term))}</td><td>${signed(f.v,4)}</td></tr>`).join('')}</tbody></table>
    <p>${t('Độ dài mỗi thanh so với cụm có tác động mạnh nhất trong email. Các từ hiển thị chỉ giải thích một phần tổng điểm.','Bars are relative to the strongest term in this email. Displayed terms explain only part of the total score.')}</p>
  </div></details>`;
}
function verdict(r){
  const spam=r.label===1;
  const low=r.known<4||r.known/r.size<.35;
  const warning=low?t('Ít từ khớp với dữ liệu huấn luyện. Hãy thêm ngữ cảnh để kiểm tra lại.','Few words matched the model. Add more context and check again.'):
    r.unsure?t('Chưa rõ ngôn ngữ chính. Hãy chọn ngôn ngữ email ở bước 1 rồi thử lại.','Language detection is uncertain. Select the email language in step 1 and try again.'):
    Math.abs(r.score)<.15?t('Điểm rất gần ngưỡng phân loại. Hãy đọc lại email trước khi quyết định.','The score is close to the decision boundary. Review the email before acting.'):'';
  const top=r.factors.slice(0,5),max=Math.abs(top[0].v)||1;
  return `<div class="result ${spam?'spam':''}"><div class="copy">
    <div class="eyebrow">${icon(spam?'info':'verdict')}${t('Dự đoán','Prediction')}</div>
    <div class="verdict">${spam?junk():ham()}</div>
    <p>${spam?t('Xác minh người gửi trước khi mở liên kết hay tệp đính kèm.','Verify the sender before opening links or attachments.'):t('Thư không bị gắn cờ. Bạn vẫn nên kiểm tra người gửi.','The model did not flag spam. Still check the sender.')}</p>
  </div>${art(spam)}</div>
  ${warning?`<p class="hint">${icon('info')}${warning}</p>`:''}
  <section class="signals">
    <h3>${t('Từ và cụm từ ảnh hưởng nhiều nhất','Most influential terms')}</h3>
    <div class="factorhead"><span>${t('Từ trong thư','Terms')}</span><span>${t('Mức ảnh hưởng','Impact')}</span><span>${t('Nghiêng về','Favors')}</span></div>
    ${top.map(f=>`<div class="signal ${f.v>0?'hot':'cool'}"><span class="word" dir="auto">${esc(displayTerm(f.term))}</span><span class="track"><i style="width:${100*Math.abs(f.v)/max}%"></i></span><b>${f.v===0?'—':f.v>0?junk():ham()}</b></div>`).join('')}
  </section>${explain(r)}`;
}
function renderResult(){
  if(page!=='check')return;
  const r=result,button=$('analyze'),success=phase==='done';
  const mobile=matchMedia('(max-width:840px)').matches;
  button.disabled=!models||!hasMail()||phase==='working'||(!!r&&!mobile);
  button.classList.toggle('complete',!!r);
  button.innerHTML=r?(mobile?icon('down')+t('Xem kết quả','View result'):success?icon('check')+t('Đã phân loại','Classified'):icon('info')+t('Chưa đủ dữ liệu','More text needed')):
    phase==='working'?t('Đang phân tích…','Analyzing…'):icon('scan')+t('Phân loại email','Classify email');
  const section=$('prediction');
  section.classList.toggle('completed',success);
  section.classList.toggle('has-data',!!r);
  section.setAttribute('aria-busy',String(phase==='working'||phase==='loading'));
  const pill=success?`<span class="detected">${icon('translate')}${lname(r.lang)} · ${mail.lang==='auto'?t('Tự nhận diện','Detected'):t('Thủ công','Manual')}</span>`:'';
  section.innerHTML=`<div class="stephead"><h2 id="predictionLabel"><span class="number">2</span>${t('Kết quả','Result')}</h2>${pill}</div>
    ${success?verdict(r):emptyResult()}
    ${success?`<button class="edit" data-edit="true">${icon('up')}${t('Quay lại chỉnh sửa email','Back to editing')}</button>`:''}`;
  if(success)$('explain').ontoggle=e=>{if(e.target.isConnected)detailOpen=e.target.open};
}
matchMedia('(max-width:840px)').addEventListener('change',renderResult);


function experiments(){
  $('main').innerHTML=hero(t('Thực nghiệm','Evaluation'),t('Xem kết quả trên thư chưa dùng để học hoặc so sánh các thuật toán khi huấn luyện.','Review performance on held-out mail or compare models during training.'),langSeg())+
   `<div class="labnav">${seg('view',view,[['test',icon('verdict')+t('Kết quả kiểm tra','Test results')],['cv',icon('chart')+t('So sánh mô hình','Compare models')]],t('Loại kết quả','Result type'))}</div><div id="reportBody"></div>`;
  if(view==='test')testResults();else comparison();
}
function downloadRows(rows,name){
  const cols=Object.keys(rows[0]);
  const file='\uFEFF'+[cols.join(','),...rows.map(row=>cols.map(c=>row[c]).join(','))].join('\r\n');
  const url=URL.createObjectURL(new Blob([file],{type:'text/csv;charset=utf-8'}));
  const a=document.createElement('a');a.href=url;a.download='MailScope-'+benchmark+'-'+name+'.csv';a.click();
  setTimeout(()=>URL.revokeObjectURL(url),2500);
}
function testResults(){
  const sets=benchmark==='vi'?['HienVuu','DSS']:['SpamAssassin','Enron1'];
  const record=report.evaluation[benchmark+'_'+source],r=record.all_rows;
  const dataset=sets[source==='test'?0:1];
  const metric=(title,value,desc)=>`<section><span>${title}</span><strong>${pct(value)}</strong><small>${desc}</small></section>`;
  const matrixCell=(x,name,bad=false)=>`<td class="${bad?'bad':'good'}"><b>${fmt(x)}</b>${name}</td>`;
  const findings=[
    [r.tp,r.tp+r.fn,t('thư rác được phát hiện','spam emails detected'),'good'],
    [r.fp,r.fp+r.tn,t('thư thường bị báo nhầm','legitimate emails flagged'),'bad'],
    [record.language_match,r.n,t('thư có ngôn ngữ dự đoán khớp với nguồn','language choices matched the source'),'']];
  $('reportBody').innerHTML=`<article class="panel stats">
    <div class="line dataset"><div class="inline"><h2>${dataset}</h2><span class="tiny">· ${fmt(r.n)} email${t('','s')}</span></div>
    ${seg('source',source,[['test',t('Tập chính','Main test')],['external',t('Nguồn khác','External')]],t('Nguồn kiểm tra','Test source'))}</div>
    <div class="metrics">${metric('F1 spam',r.f1,t('Cân bằng precision và recall','Precision and recall balance'))}
      ${metric('Precision',r.precision,t('Tỷ lệ cảnh báo đúng','Correct spam alerts'))}
      ${metric('Recall',r.recall,t('Tỷ lệ thư rác được phát hiện','Spam detected'))}
      ${metric('Accuracy',r.accuracy,t('Tỷ lệ phân loại đúng','Correct decisions'))}</div>
    <div class="note">${icon('info')}<span>${source==='test'?t('Tập này gồm các thư giữ riêng từ nguồn chính sau khi chia nhóm.','Emails held out from the main corpus, excluded from tuning.'):t('Cùng mô hình, thử trên nguồn khác để kiểm tra khả năng tổng quát hóa.','The same models, tested on a different corpus to check generalization.')}
    ${t('Kết quả đã tính cả bước nhận diện ngôn ngữ.','Auto-detection precedes classification.')}</span></div>
  </article>
  <div class="grid charts">
    <section class="panel">${heading('dot',t('Ma trận nhầm lẫn','Confusion matrix'))}
      <table class="matrix"><thead><tr><th scope="col">${t('Nhãn thật','Actual')}</th><th scope="col">${t('Không gắn cờ','Unflagged')}</th><th scope="col">${t('Gắn cờ spam','Flagged spam')}</th></tr></thead>
        <tbody><tr><th scope="row">${ham()}</th>${matrixCell(r.tn,t('Giữ đúng','Kept'))}${matrixCell(r.fp,t('Báo nhầm','False alerts'),true)}</tr>
        <tr><th scope="row">${junk()}</th>${matrixCell(r.fn,t('Bỏ sót','Missed'),true)}${matrixCell(r.tp,t('Phát hiện','Detected'))}</tr></tbody></table>
      <p class="insight">${record.abstain?t(`${record.abstain} thư chưa đủ dữ liệu được tính vào nhóm không gắn cờ.`,`${record.abstain} unscored messages are counted as unflagged.`):t('Tất cả email trong tập này đều có dự đoán.','All emails in this dataset received predictions.')}</p>
    </section>
    <section class="panel observation">${heading('chart',t('Diễn giải kết quả','What the numbers mean'))}
      ${findings.map(([num,den,label,kind])=>`<div class="finding ${kind}"><b>${fmt(num)}<span> / ${fmt(den)}</span></b><span>${label}</span></div>`).join('')}
      <div class="line insight"><span>${t('Đang xem','Current test')} · ${lname(benchmark)} · ${dataset}</span>
        <button class="linkbtn" id="exportTest">${icon('download')}${t('Tải kết quả CSV','Save test CSV')}</button></div>
    </section>
  </div>`;
  $('exportTest').onclick=()=>downloadRows([{language:benchmark,source,dataset,...r,language_match:record.language_match,abstain:record.abstain}],source);
}
function comparison(){
  const selected=report.models[benchmark];
  const rows=cv.filter(row=>row.lang===benchmark);
  const best=rows.filter((row,i)=>rows.findIndex(x=>x.model===row.model)===i);
  const config=selected.selected;
  const ngram=n=>String(n)==='1'?'1':'1–'+n;
  $('reportBody').innerHTML=`<div class="grid charts topcharts">
    <section class="panel">${heading('chart',t('So sánh thuật toán','Algorithm comparison'))}
      <div class="tiny">${t('F1 spam trung bình qua 5 lượt kiểm định của cấu hình tốt nhất từng thuật toán.','Mean spam F1 across five folds for each algorithm’s best setting.')}</div>
      <div class="rank">${best.map((row,i)=>`<div class="rankrow"><div class="line"><span>${esc(row.model)}</span><strong>${pct(row.f1)}</strong></div>
        <div class="track"><span class="${i===0?'top':''}" style="width:${Number(row.f1)*100}%"></span></div></div>`).join('')}</div>
    </section>
    <section class="panel chosen">${heading('verdict',t('Mô hình được chọn','Selected model'))}
      <div class="line"><h3>${esc(config.model)}</h3><b>${pct(selected.cv_f1)}</b></div>
      <p>TF-IDF · n-gram ${ngram(config.max_ngram)} · min_df = ${config.min_df} · ${config.param} = ${config.value}</p>
      <p>${t(`Dùng ${fmt(selected.dev_n)} thư trong tập phát triển để chia 5 phần. Chỉ bổ sung ${fmt(selected.augment_n)} ví dụ vào phần huấn luyện ở mỗi lượt.`,`Split ${fmt(selected.dev_n)} development emails into 5 folds. Add ${fmt(selected.augment_n)} supplemental examples to the training portion only.`)}</p>
      <p class="insight">${t('Với cùng cấu hình, F1 khi bỏ dữ liệu bổ sung là','With the same settings but no supplemental data, F1 was')} <b>${pct(selected.without_support.mean)}</b>. ${t('Điểm ở đây chỉ dùng để chọn mô hình.','These scores are used for model selection only.')}</p>
    </section></div>
    <section class="panel tablepanel">
      <div class="line boxhead"><h2>${t('Chi tiết kiểm định','Cross-validation details')} · ${rows.length} ${t('cấu hình','settings')}</h2>
        <button class="outline" id="download">${icon('download')}${t('Tải bảng CSV','Download CSV')}</button></div>
      <div class="tablewrap" tabindex="0" role="region" aria-label="${t('Bảng kiểm định cuộn được','Scrollable cross-validation table')}"><table class="detail"><thead><tr>
        ${[t('Thuật toán','Model'),'n-gram','min_df',t('Tham số','Parameter'),'Precision','Recall','F1','σ F1'].map(k=>`<th scope="col">${k}</th>`).join('')}</tr></thead>
        <tbody>${rows.map(row=>`<tr><td>${esc(row.model)}</td><td>${ngram(row.max_ngram)}</td><td>${row.min_df}</td><td>${row.param} = ${row.value}</td><td>${pct(row.precision)}</td><td>${pct(row.recall)}</td><td><b>${pct(row.f1)}</b></td><td>${pct(row.f1_std)}</td></tr>`).join('')}</tbody></table></div>
      <p class="tiny">${t('σ F1 là độ lệch chuẩn qua năm lượt. Các cấu hình được xếp theo F1 trung bình.','σ F1 is the standard deviation across five folds. Models are ranked by mean F1.')}</p>
    </section>`;
  $('download').onclick=()=>downloadRows(rows,'CV');
}
function dataPage(){
 const m=report.models[benchmark],vi=benchmark==='vi',a=report.audit[vi?'vietnamese':'spamassassin'],other=report.audit[vi?'vi_other':'enron1'];
 const link=(url,label)=>`<a href="${url}" target="_blank" rel="noopener noreferrer">${label} ↗</a>`;
 const stat=(n,txt)=>`<section><strong>${fmt(n)}</strong><span>${txt}</span></section>`;
 const step=(i,title,desc)=>`<div class="step"><span>${i}</span><div><h3>${title}</h3><p>${desc}</p></div></div>`;
 const split=(label,obj)=>{
  const total=obj[0]+obj[1];return `<div class="split"><div class="line"><h3>${label}</h3><b>${fmt(total)}</b></div>
  <div class="mix"><i style="width:${obj[0]/total*100}%"></i></div><div class="line"><span class="tiny">${t('Thư thường','Legitimate')} · ${fmt(obj[0])}</span><span class="tiny">Spam · ${fmt(obj[1])}</span></div></div>`};
 $('main').innerHTML=hero(t('Dữ liệu và phương pháp','Data and method'),t('Mỗi ngôn ngữ có một bộ lọc và hai nguồn kiểm tra riêng.','Each language has its own classifier and two independent evaluation sources.'),langSeg())+`
 <section class="panel stats"><div class="line"><h2>${vi?'HienVuu · Detect-Spam-Email':'Apache SpamAssassin'}</h2><span class="detection">${icon('db')}${t('Nguồn chính','Core corpus')}</span></div>
 <div class="metrics">${stat(a.raw,t('Dòng ban đầu','Raw rows'))}${stat(a.kept,t('Thư sau làm sạch','Retained emails'))}${stat(a.ham,t('Thư thường','Legitimate'))}${stat(a.spam,t('Thư rác','Spam'))}</div>
 <p class="note">${icon('info')}<span>${t(`Đã loại ${fmt(a.empty)} dòng trống, ${fmt(a.duplicates)} bản trùng và ${fmt(a.conflicting_rows)} dòng có nhãn mâu thuẫn. Còn ${fmt(a.groups)} nhóm để chia dữ liệu.`,`Removed ${fmt(a.empty)} empty rows, ${fmt(a.duplicates)} duplicates and ${fmt(a.conflicting_rows)} rows with conflicting labels. The split uses ${fmt(a.groups)} groups.`)}</span></p></section>
 <div class="grid charts"><section class="panel">${heading('chart',t('Phân bố dữ liệu','Data distribution'))}
 ${split(t('Phát triển','Development'),a.split_counts.dev)}${split(t('Tập kiểm tra chính','Main test'),a.split_counts.test)}
 ${split(t('Nguồn kiểm tra khác','External test')+' · '+(vi?'DSS':'Enron1'),[other.ham,other.spam])}
 <p class="insight">${t('Dữ liệu bổ sung chỉ dùng để học','Training-only supplement')} · <b>${fmt(m.augment_n)}</b> ${t('thư mô phỏng.','synthetic emails.')} ${vi?t('Gồm 1.728 thư kịch bản và 48 thư ngắn. Nhãn phishing được gộp vào spam.','Includes 1,728 scenarios and 48 short examples. Phishing counts as spam.'):t('Đây là 48 ví dụ tự viết dành cho các tình huống ngắn.','These 48 original examples cover short messages.')}</p></section>
 <section class="panel">${heading('spark',t('Cách mô hình hoạt động','How it works'))}
 ${step('1',t('Chuẩn hóa và chọn ngôn ngữ','Normalize and route'),t('Thay liên kết, địa chỉ email và số bằng mã chung. Bỏ dấu khi so khớp. Naive Bayes chọn tiếng Việt hoặc tiếng Anh. Bạn có thể chọn lại thủ công.','Links, addresses and numbers are replaced. Accents are folded. Naive Bayes routes to Vietnamese or English. You can override it.'))}
 ${step('2',t('Biểu diễn bằng TF-IDF','Compute TF-IDF'),t(`Ghép các từ liền nhau thành cụm dài tới ${m.selected.max_ngram} từ. Chỉ học từ điển và trọng số trên phần huấn luyện của mỗi lượt.`,`Build sequences of up to ${m.selected.max_ngram} words. Vocabulary and weights are fitted on each training fold only.`))}
 ${step('3',t('Phân loại và giải thích','Classify and explain'),t('Chọn mô hình theo F1 spam. Mỗi đặc trưng đóng góp một phần vào điểm, cho biết vì sao dự đoán nghiêng về một nhãn.','Select by spam F1. Each feature contributes to the score, which explains the direction of the prediction.'))}</section></div>
 <section class="panel sources"><h2>${t('Nguồn và giới hạn','Sources and limitations')}</h2><p>${vi?t('Bộ chính có nhiều thư thông báo được soạn theo mẫu. Các thư có độ tương đồng Jaccard từ 0,65 trên tập cụm ba từ được gom cùng nhóm. Nguồn ngoài nhỏ và chưa được xác minh độc lập về chất lượng nhãn.','Many messages follow templates. A Jaccard similarity of at least 0.65 on word trigram sets links them into groups. External labels have not been independently verified.'):t('Thư chủ yếu là tiếng Anh từ các bộ dữ liệu cũ. Các tiêu đề liên quan hoặc phần thân trùng dài được chia cùng nhóm.','These older corpora contain mostly English emails. Matching subject threads or long identical bodies stay together.')}</p>
 <p>${t('Mô hình có thể nhầm thư ngắn, thư trộn hai ngôn ngữ hoặc bản tin đã đăng ký. Luôn xem lại trước khi xóa thư.','Short, mixed-language or opt-in messages can be misclassified. Review mail before deleting it.')}</p>
 <div class="sources-list">${vi?[link('https://github.com/HienVuu/Detect-Spam-Email','HienVuu'),link('https://github.com/tantaitu/email_detector','tantaitu'),link('https://github.com/megadiiiii/dss-naive-bayes','DSS')].join(''):[link('https://spamassassin.apache.org/old/publiccorpus/readme.html','SpamAssassin'),link('https://www2.aueb.gr/users/ion/data/enron-spam/','Enron-Spam')].join('')}</div></section>`;
}

document.addEventListener('click',event=>{
  const el=event.target.closest('button');
  if(!el||el.disabled)return;
  const d=el.dataset;
  if(d.sample){loadSample(d.sample);return}
  if(d.edit){focusAt($('body'));goTo($('compose'));return}
  if(d.page){
    if(d.page!==page){page=d.page;shell()}
    focusAt(document.querySelector('main h1'));
    window.scrollTo(0,0);return;
  }
  const control=['ui','bench','view','source'].find(name=>d[name]);
  if(!control||el.getAttribute('aria-pressed')==='true')return;
  if(control==='ui')ui=d.ui;
  if(control==='bench')benchmark=d.bench;
  if(control==='view')view=d.view;
  if(control==='source')source=d.source;
  shell();
  focusAt(document.querySelector(`[data-${control}="${d[control]}"]`));
});
document.addEventListener('keydown',e=>{
  if(page==='check'&&!$('sampleDialog').open&&e.key==='Enter'&&(e.metaKey||e.ctrlKey)&&!e.isComposing){
    e.preventDefault();
    if(hasMail())run();else focusAt($('body'));
  }
});
shell();
(async()=>{
  try {
    models=await MailEngine.load($('weights').textContent);
    $('weights').remove();phase='ready';
  }catch(e){phase='fail';console.error(e)}
  renderResult();
})();
