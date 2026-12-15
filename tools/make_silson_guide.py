# -*- coding: utf-8 -*-
"""PC용 안내장.html → 웹·휴대폰용 silson-guide.html 만들기.
사용: python make_silson_guide.py <안내장.html> <silson-guide.html>
PC 안내장(Launcher/Apps/실손보험_고객안내장/안내장.html)을 고친 뒤 이 스크립트로 다시 만들면 됩니다.
추가하는 것: 휴대폰 '카카오톡으로 보내기'(공유 창), 보험료 빈칸 막기, 고객이름 파일명, 휴대폰·폴드 화면 배치."""
import sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
def rep(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:60]); s = s.replace(a, b)
rep("@page{size:A4 portrait;margin:5mm}",
"button.kakao{display:none;background:#fee500;color:#191600;font-size:16px;font-weight:900;padding:14px 19px}.status.warn{color:#b42318;font-weight:700}input.need{border-color:#d92d20;box-shadow:0 0 0 3px #fecdca}"
"@media(max-width:800px){.tools{padding:16px}h1{font-size:20px}.help{font-size:13px;margin-bottom:12px}.fields{gap:10px}.fields label:nth-child(3),.fields label:nth-child(4){grid-column:1/-1}.buttons{gap:8px}.buttons button{flex:1;padding:10px 8px;font-size:13px}.buttons button.kakao{flex-basis:100%;padding:14px;font-size:16px}}"
"@media(min-width:700px) and (max-width:1000px){body{display:grid;grid-template-columns:300px 1fr;align-items:start}.tools{margin:12px;position:sticky;top:12px}.fields{grid-template-columns:1fr}.fields label:nth-child(n){grid-column:auto}.paper{margin:12px}.buttons button{flex:1 1 40%}.buttons button.kakao{flex-basis:100%}}"
"@page{size:A4 portrait;margin:5mm}")
rep('<div class="buttons"><button id="copy">', '<div class="buttons"><button class="kakao" id="share">💬 카카오톡으로 보내기</button><button id="copy">')
rep("function download(blob,filename){",
r"""function fileName(){return (document.getElementById('name').value.trim()||'고객').replace(/[\\/:*?"<>|]/g,'')+'님_실손안내장.png'}
function needPremium(){const p=document.getElementById('premium'),st=document.getElementById('status');if(p.value.replace(/[^0-9]/g,''))return false;st.textContent='⚠ 보장보험료를 입력해 주세요. 보험료가 비어 있으면 안내장에 0원으로 나갑니다.';st.classList.add('warn');p.classList.add('need');p.focus();return true}
document.getElementById('premium').addEventListener('input',e=>{if(e.target.value.replace(/[^0-9]/g,'')){e.target.classList.remove('need');document.getElementById('status').classList.remove('warn')}});
function download(blob,filename){""")
rep(" render();\n if(!navigator.clipboard||", " if(needPremium())return;\n render();\n if(!navigator.clipboard||")
rep(r"""document.getElementById('download').onclick=()=>{render();canvas.toBlob(blob=>download(blob,(document.getElementById('name').value||'고객').replace(/[\\/:*?"<>|]/g,'')+'_보험안내.png'),'image/png')};""",
r"""document.getElementById('download').onclick=()=>{if(needPremium())return;render();canvas.toBlob(blob=>download(blob,fileName()),'image/png')};
// 휴대폰: 공유 창으로 카카오톡에 바로 보내기 (파일 공유를 지원하는 휴대폰·태블릿에서만 보임)
const shareButton=document.getElementById('share');
const touch=matchMedia('(pointer:coarse)').matches;
let canShareFiles=false;try{canShareFiles=!!(navigator.canShare&&navigator.canShare({files:[new File(['x'],'a.png',{type:'image/png'})]}))}catch(e){}
if(touch&&canShareFiles){shareButton.style.display='block';copyButton.style.display='none';}
shareButton.onclick=async()=>{
 const status=document.getElementById('status');
 if(needPremium())return;
 if(!fontsReady||!original.complete||!original.naturalWidth||(document.getElementById('product').value.includes('유병력자용')&&!impairedOriginal.naturalWidth)){status.textContent='이미지를 불러오는 중입니다. 잠시 후 다시 눌러 주세요.';return;}
 render();shareButton.disabled=true;
 try{
  const blob=await new Promise((resolve,reject)=>canvas.toBlob(b=>b?resolve(b):reject(new Error('이미지 생성 실패')),'image/png'));
  const file=new File([blob],fileName(),{type:'image/png'});
  await navigator.share({files:[file]});
  status.textContent='공유 창에서 카카오톡을 골라 보내면 끝이에요.';
 }catch(error){
  if(error&&error.name==='AbortError')status.textContent='보내기를 취소했어요.';
  else status.textContent='공유가 안 됐어요. PNG 이미지 저장 후 카카오톡에서 사진으로 보내 주세요.';
 }finally{shareButton.disabled=false;}
};""")
open(dst, 'w', encoding='utf-8').write(s)
print('ok', dst)
