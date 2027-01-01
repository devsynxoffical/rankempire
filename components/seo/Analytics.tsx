import site from '@/content/site.json';

// Google Analytics 4 plus lead-action tracking.
// GA4 loads only when content/site.json has a "ga4" Measurement ID (G-XXXXXXX).
// Lead actions are sent as GA4 events (mark them as key events in GA4 Admin):
//   generate_lead (valid contact form only), audit_start (hero audit box, when filled), sign_up (newsletter), faq_ask (FAQ question box),
//   whatsapp_click (also counted first-party by /wa/count.php), book_call_click, phone_click, email_click.
// The same clicks are also sent to the Meta Pixel as standard Lead / Contact / Schedule events.
const TRACK = `(function(){
function ev(name,params){try{if(window.gtag)window.gtag('event',name,params||{});}catch(e){}}
function fb(name){try{if(window.fbq)window.fbq('track',name);}catch(e){}}
function count(a){try{var w=a.closest('.wa-fab')?'float':(a.closest('.wa-band')?'band':'inline');var d=new URLSearchParams({p:location.pathname,w:w});if(navigator.sendBeacon)navigator.sendBeacon('/wa/count.php',d);else fetch('/wa/count.php',{method:'POST',body:d,keepalive:true});}catch(e){}}
document.addEventListener('click',function(e){
  var a=e.target&&e.target.closest?e.target.closest('a'):null;if(!a)return;
  var h=a.getAttribute('href')||'';var p={page_path:location.pathname,link_url:h};
  if(h.indexOf('wa.me/')>-1){ev('whatsapp_click',p);fb('Contact');count(a);}
  else if(h.indexOf('/book-a-call')===0||h.indexOf('calendar.app.google')>-1||h.indexOf('calendar.google.com')>-1){ev('book_call_click',p);fb('Schedule');}
  else if(h.indexOf('tel:')===0){ev('phone_click',p);fb('Contact');}
  else if(h.indexOf('mailto:')===0){ev('email_click',p);fb('Contact');}
},true);
document.addEventListener('submit',function(e){
  var f=e.target;if(!f||f.tagName!=='FORM')return;
  var p={page_path:location.pathname};
  if(f.classList.contains('ycf')){if(!f.checkValidity||f.checkValidity()){p.form='contact_form';ev('generate_lead',p);}}
  else if(f.classList.contains('audit')){var i=f.querySelector('input');if(i&&String(i.value||'').trim()){p.form='hero_audit';ev('audit_start',p);}}
  else if(f.id==='nl'){ev('sign_up',{page_path:location.pathname,method:'newsletter'});}
  else if(f.id==='fxa'){ev('faq_ask',p);}
  fb('Lead');
},true);
})();`;

export default function Analytics() {
  const id = (site as { ga4?: string }).ga4 || '';
  return (
    <>
      {id && (
        <>
          <script src={`https://www.googletagmanager.com/gtag/js?id=${id}`} async />
          <script id="ga4" dangerouslySetInnerHTML={{ __html: `window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments);}window.gtag=gtag;gtag('js',new Date());gtag('config','${id}');` }} />
        </>
      )}
      <script id="lead-events" dangerouslySetInnerHTML={{ __html: TRACK }} />
    </>
  );
}
