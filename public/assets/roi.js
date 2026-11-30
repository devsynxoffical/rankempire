// SEO ROI calculator for /seo-tools/seo-roi-calculator/. Runs in the browser only, nothing is sent anywhere.
(function(){var r=document.getElementById('roi');if(!r)return;var $=function(i){return document.getElementById(i)};var f=function(n){return '$'+Math.round(n).toLocaleString('en-US')};
function calc(){var c=parseFloat($('r-cost').value)||0,l=parseFloat($('r-leads').value)||0,cr=(parseFloat($('r-close').value)||0)/100,v=parseFloat($('r-value').value)||0;
var cust=l*cr,rev=cust*v,roi=c>0?(rev-c)/c*100:0,be=(cr*v)>0?c/(cr*v):0;
$('r-out').innerHTML='<div class="res" style="display:grid;grid-template-columns:repeat(auto-fit,minmax(130px,1fr));gap:14px;width:100%;box-sizing:border-box"><p><b>'+cust.toFixed(1)+'</b> new customers a month</p><p><b>'+f(rev)+'</b> revenue from SEO a month</p><p><b>'+(c>0?Math.round(roi)+'%':'n/a')+'</b> return on SEO spend</p><p><b>'+(be>0?be.toFixed(1):'n/a')+'</b> extra leads a month to break even</p><p><b>'+f(rev*12-c*12)+'</b> net return over 12 months at this rate</p></div>';}
['r-cost','r-leads','r-close','r-value'].forEach(function(i){$(i).addEventListener('input',calc)});calc();})();
