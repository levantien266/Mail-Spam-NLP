// Tương đương text_utils.py, CountVectorizer(binary=True) và TF-IDF dưới tuyến tính.
const MailEngine = (() => {
  const encoder = new TextEncoder();
  const words = s => (s || '').normalize('NFKC').toLowerCase()
    .replace(/\b(?:https?:\/\/|ftp:\/\/|www\.)\S+/gu,' urltoken ')
    .replace(/[\p{L}\p{N}_.+\-]+@[\p{L}\p{N}_.\-]+\.[a-z]{2,}/gu,' mailtoken ')
    .replace(/\p{Nd}+/gu,' numtoken ').match(/\p{L}{2,}/gu) || [];
  const fold = s => s.replace(/đ/g,'d').normalize('NFD').replace(/\p{Mn}/gu,'');
  const terms = (subject,body) => [...words(subject.replace(/^\s*(?:\[spam\]|\*+spam\*+)\s*/iu,'')),...words(body)];
  async function id(t) {
    const buf = await crypto.subtle.digest('SHA-256',encoder.encode(fold(t)));
    return Array.from(new Uint8Array(buf,0,8),v=>v.toString(16).padStart(2,'0')).join('');
  }
  async function load(raw) {
    const bin = atob(raw.trim()), buf = new Uint8Array(bin.length);
    for (let i=0;i<buf.length;i++) buf[i]=bin.charCodeAt(i);
    const stream = new Blob([buf]).stream().pipeThrough(new DecompressionStream('gzip'));
    return await new Response(stream).json();
  }
  function classify(models,ids,tokens,choice='auto') {
    const unique = new Set(ids);
    let diff=models.router.bias, lexical=0, absSum=0;
    for(const hash of unique) {
      const v=models.router.vocab[hash];
      if(v!==undefined) {diff+=v;absSum+=Math.abs(v);lexical++}
    }
    const detected=diff>0?'vi':'en', lang=choice==='auto'?detected:choice;
    const m=models[lang], counts=new Map(), labels=new Map();
    let known=0;
    for(let i=0;i<ids.length;i++) {
      if(m.vocab[ids[i]]) known++;
      let name='';
      for(let j=i;j<ids.length && j<i+m.n;j++){
        name+=(j===i?'':' ')+ids[j];
        if(!m.vocab[name])continue;
        counts.set(name,1+(counts.get(name)||0));
        if(!labels.has(name)) labels.set(name,tokens.slice(i,j+1).join(' '));
      }
    }
    const common={lang,detected,known,size:ids.length,model:m.model,
      unsure:choice==='auto' && (lexical<2 || Math.abs(diff)<0.23*absSum)};
    if(!counts.size)return {...common,label:null};
    let norm=0;
    const factors=[];
    for(const [key,tf] of counts) {
      const [idf,w]=m.vocab[key], x=(1+Math.log(tf))*idf;
      norm+=x*x;
      factors.push({term:labels.get(key),v:x*w});
    }
    norm=Math.sqrt(norm);
    let score=m.bias;
    for(const f of factors){f.v/=norm;score+=f.v}
    factors.sort((a,b)=>Math.abs(b.v)-Math.abs(a.v));
    return {...common,score,label:score>0?1:0,bias:m.bias,factors};
  }
  async function predict(models,subject,body,choice='auto') {
    if(!['auto','vi','en'].includes(choice))throw Error('Invalid language');
    const tokens=terms(subject,body);
    const distinct=[...new Set(tokens)];
    const keys=new Map(await Promise.all(distinct.map(async w=>[w,await id(w)])));
    return classify(models,tokens.map(t=>keys.get(t)),tokens,choice);
  }
  return {load,predict,classify,terms};
})();
