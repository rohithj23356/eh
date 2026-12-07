let selected = "evil_twin";
document.querySelectorAll(".scenario").forEach(btn => {
  btn.addEventListener("click", () => {
    document.querySelectorAll(".scenario").forEach(x => x.classList.remove("selected"));
    btn.classList.add("selected");
    selected = btn.dataset.scenario;
  });
});
async function runScenario(){
  const button=document.getElementById("runBtn");
  button.disabled=true; button.textContent="Running simulation...";
  try{
    const response=await fetch("/api/simulate",{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify({scenario:selected})});
    const data=await response.json();
    if(!data.ok) throw new Error(data.error || "Simulation failed");
    render(data.state);
  }catch(e){alert(e.message)}
  finally{button.disabled=false;button.textContent="▶ Run selected simulation";}
}
async function resetLab(){
  const response=await fetch("/api/reset",{method:"POST"});
  const data=await response.json(); render(data.state);
}
function render(state){
  document.getElementById("deviceCount").textContent=state.devices.length;
  document.getElementById("alertCount").textContent=state.alerts.length;
  document.getElementById("scanCount").textContent=state.scans;
  const findings=document.getElementById("findings");
  document.getElementById("emptyState").style.display=state.alerts.length?"none":"block";
  findings.innerHTML=state.alerts.map(a=>`<article class="finding ${a.severity.toLowerCase()}"><span class="severity">${a.severity} · ${a.score}/100</span><h3>${escapeHtml(a.title)}</h3><p>${escapeHtml(a.description)}</p></article>`).join("");
  const rows=document.getElementById("deviceRows");
  rows.innerHTML=state.devices.length?state.devices.map(d=>`<tr><td><b>${escapeHtml(d.name)}</b></td><td>${escapeHtml(d.ip)}</td><td>${escapeHtml(d.mac)}</td><td>${escapeHtml(d.kind)}</td><td><span class="tag ${d.status==="Unknown"?"bad":d.status==="Simulated"?"warn":""}">${escapeHtml(d.status)}</span></td></tr>`).join(""):'<tr><td colspan="5" class="no-data">No simulated devices yet.</td></tr>';
  const log=document.getElementById("eventLog");
  log.innerHTML=state.events.length?state.events.slice().reverse().map(e=>`<div class="event"><time>${escapeHtml(e.time)}</time><div><b>${escapeHtml(e.type)}</b><p>${escapeHtml(e.message)}</p></div></div>`).join(""):'<p class="no-data">No events recorded.</p>';
}
function escapeHtml(value){return String(value).replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));}
