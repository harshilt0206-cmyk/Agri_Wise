import { useEffect, useState } from "react";
import {
  Activity, ArrowRight, BarChart3, CheckCircle2, Home, Leaf, Menu,
  MessageCircle, Search, ShieldCheck, Sprout, Stethoscope, UploadCloud,
  X, TrendingUp, Settings
} from "lucide-react";
import "./App.css";

const API = "http://127.0.0.1:8000";
const categories = [
  ["Vegetables","vegetables"],["Fruits","fruits"],["Grains & millets","grains_and_millets"],
  ["Pulses","pulses"],["Oilseeds","oilseeds"],["Spices","spices"],
  ["Plantation crops","plantation_crops"],["Commercial crops","commercial_crops"],
  ["Flowers","flowers"],["Fodder crops","fodder_crops"]
];

async function readResponse(response) {
  const data = await response.json().catch(() => ({}));
  if (!response.ok) {
    const detail = data.detail;
    throw new Error(typeof detail === "string" ? detail : JSON.stringify(detail || data));
  }
  return data;
}

function pickText(value, fallback="") {
  if (value == null) return fallback;
  if (typeof value === "string" || typeof value === "number") return String(value);
  return fallback;

}


const cropImageMap = {
  tomato: "https://images.unsplash.com/photo-1546094096-0df4bcaaa337?auto=format&fit=crop&w=800&q=85",
  drumstick: "https://images.unsplash.com/photo-1518977676601-b53f82aba655?auto=format&fit=crop&w=800&q=85",
  moringa: "https://images.unsplash.com/photo-1518977676601-b53f82aba655?auto=format&fit=crop&w=800&q=85",
  brinjal: "https://images.unsplash.com/photo-1659261200822-7f4b8f0f9e31?auto=format&fit=crop&w=800&q=85",
  eggplant: "https://images.unsplash.com/photo-1659261200822-7f4b8f0f9e31?auto=format&fit=crop&w=800&q=85",
  okra: "https://images.unsplash.com/photo-1597362925123-77861d3fbac7?auto=format&fit=crop&w=800&q=85",
  "cluster beans": "https://images.unsplash.com/photo-1567375698348-5d9d5ae99de0?auto=format&fit=crop&w=800&q=85",
  banana: "https://images.unsplash.com/photo-1571771894821-ce9b6c11b08e?auto=format&fit=crop&w=800&q=85",
  papaya: "https://images.unsplash.com/photo-1517282009859-f000ec3b26fe?auto=format&fit=crop&w=800&q=85",
  pomegranate: "https://images.unsplash.com/photo-1541344999736-83eca272f6fc?auto=format&fit=crop&w=800&q=85",
  mango: "https://images.unsplash.com/photo-1553279768-865429fa0078?auto=format&fit=crop&w=800&q=85",
  coconut: "https://images.unsplash.com/photo-1550828484-5c7c8c8f5b30?auto=format&fit=crop&w=800&q=85",
  rice: "https://images.unsplash.com/photo-1536304993881-ff6e9eefa2a6?auto=format&fit=crop&w=800&q=85",
  paddy: "https://images.unsplash.com/photo-1536304993881-ff6e9eefa2a6?auto=format&fit=crop&w=800&q=85",
  wheat: "https://images.unsplash.com/photo-1574323347407-f5e1ad6d020b?auto=format&fit=crop&w=800&q=85",
  ragi: "https://images.unsplash.com/photo-1574323347407-f5e1ad6d020b?auto=format&fit=crop&w=800&q=85",
  maize: "https://images.unsplash.com/photo-1551754655-cd27e38d2076?auto=format&fit=crop&w=800&q=85",
  groundnut: "https://images.unsplash.com/photo-1567892737950-30c4db37cd89?auto=format&fit=crop&w=800&q=85",
  sunflower: "https://images.unsplash.com/photo-1470252649378-9c29740c9fa8?auto=format&fit=crop&w=800&q=85",
  chilli: "https://images.unsplash.com/photo-1588252303782-cb80119abd6d?auto=format&fit=crop&w=800&q=85",
  pepper: "https://images.unsplash.com/photo-1599909533730-f9d4c4b9d3c1?auto=format&fit=crop&w=800&q=85",
  onion: "https://images.unsplash.com/photo-1508747703725-719777637510?auto=format&fit=crop&w=800&q=85",
  potato: "https://images.unsplash.com/photo-1518977676601-b53f82aba655?auto=format&fit=crop&w=800&q=85",
  cucumber: "https://images.unsplash.com/photo-1604977042946-1eecc30f269e?auto=format&fit=crop&w=800&q=85",
  carrot: "https://images.unsplash.com/photo-1445282768818-728615cc910a?auto=format&fit=crop&w=800&q=85",
  cauliflower: "https://images.unsplash.com/photo-1568584711271-6c929fb49e03?auto=format&fit=crop&w=800&q=85",
  cabbage: "https://images.unsplash.com/photo-1594282486552-05b4d80fbb9f?auto=format&fit=crop&w=800&q=85",
  beans: "https://images.unsplash.com/photo-1567375698348-5d9d5ae99de0?auto=format&fit=crop&w=800&q=85",
  peas: "https://images.unsplash.com/photo-1587735243615-c03f25aaff15?auto=format&fit=crop&w=800&q=85",
  grapes: "https://images.unsplash.com/photo-1537640538966-79f369143f8f?auto=format&fit=crop&w=800&q=85",
  watermelon: "https://images.unsplash.com/photo-1563114773-84221bd62daa?auto=format&fit=crop&w=800&q=85",
  papaya: "https://images.unsplash.com/photo-1517282009859-f000ec3b26fe?auto=format&fit=crop&w=800&q=85"
};

const defaultCropImage =
  "https://images.unsplash.com/photo-1500382017468-9049fed747ef?auto=format&fit=crop&w=800&q=85";

function getCropImage(name) {
  const key = String(name || "").toLowerCase().trim();
  return cropImageMap[key] || defaultCropImage;
}


function CropSummary({ data }) {
  if (!data) return null;

  const root = data.crop_planner_result || data.agent2_result || data;
  const crops = root.top_five_crop_recommendations || root.top_crops || [];
  const groups = root.mixed_crop_plans || [];

  const plans = groups.flatMap(group =>
    (group.plans || []).map(plan => ({
      size: group.combination_size,
      crops: Array.isArray(plan.crops) ? plan.crops : []
    }))
  );

  const cropName = crop =>
    typeof crop === "string"
      ? crop
      : crop?.crop_name || crop?.name || "Crop";

  const cropCards = crops.slice(0, 10);

  return (
    <section className="panel farmer-results">

      <div className="panel-heading">
        <div>
          <span className="eyebrow">YOUR FARM PLAN</span>
          <h3>Crop recommendations</h3>
          <p>Explore suitable crops and possible combinations for your land.</p>
        </div>
        <span className="soft-tag">Decision support</span>
      </div>

      <div
        style={{
          height: "190px",
          borderRadius: "16px",
          marginBottom: "24px",
          backgroundImage:
            "linear-gradient(90deg,rgba(15,45,25,.65),rgba(15,45,25,.05)),url(https://images.unsplash.com/photo-1500382017468-9049fed747ef?auto=format&fit=crop&w=1400&q=85)",
          backgroundSize: "cover",
          backgroundPosition: "center",
          display: "flex",
          alignItems: "center",
          padding: "28px",
          color: "white"
        }}
      >
        <div>
          <h2 style={{ margin: 0, fontSize: "25px" }}>Your land. Your possibilities.</h2>
          <p>Explore crop choices for a smarter farming plan.</p>
        </div>
      </div>

      <h4 className="summary-subtitle">Top crop choices</h4>

      {cropCards.length ? (
        <div className="crop-result-grid">
          {cropCards.map((crop, i) => {
            const name = cropName(crop);
            const reasons =
              typeof crop === "object" && Array.isArray(crop?.reasons)
                ? crop.reasons.slice(0, 2).join(". ")
                : "Review the local season, water and input requirements before planting.";

            return (
              <article
                className="crop-result-card"
                key={`${name}-${i}`}
              >
                <div
                  className="crop-photo"
                  style={{
                    backgroundImage: `linear-gradient(0deg,rgba(0,0,0,.65),transparent 65%),url(${getCropImage(name)})`,
                    backgroundSize: "cover",
                    backgroundPosition: "center",
                    position: "relative"
                  }}
                >
                  <span>{i + 1}</span>
                  <strong
                    style={{
                      position: "absolute",
                      bottom: "15px",
                      left: "16px",
                      color: "white",
                      fontSize: "20px",
                      textShadow: "0 2px 5px #333"
                    }}
                  >
                    {name}
                  </strong>
                </div>

                <div className="crop-result-copy">
                  <p>{reasons}</p>
                  <small>
                    {typeof crop === "object" && crop?.duration_days
                      ? `Approx. ${crop.duration_days} days`
                      : "Duration varies by variety and season"}
                  </small>
                </div>
              </article>
            );
          })}
        </div>
      ) : (
        <p className="plain-summary">No individual crop options were returned.</p>
      )}

      <h4 className="summary-subtitle">Suggested crop combinations</h4>

      {plans.length ? (
        <div className="combination-list">
          {plans.slice(0, 9).map((plan, i) => (
            <div className="combination-row" key={i}>
              <div
                style={{
                  display: "grid",
                  gridTemplateColumns: `repeat(${Math.min(plan.crops.length, 4)}, 1fr)`,
                  gap: "5px",
                  height: "125px",
                  overflow: "hidden",
                  borderRadius: "10px",
                  marginBottom: "12px"
                }}
              >
                {plan.crops.slice(0, 4).map((crop, j) => {
                  const name = cropName(crop);
                  return (
                    <div
                      key={j}
                      style={{
                        backgroundImage: `linear-gradient(0deg,rgba(0,0,0,.55),transparent 70%),url(${getCropImage(name)})`,
                        backgroundSize: "cover",
                        backgroundPosition: "center",
                        borderRadius: "8px",
                        display: "flex",
                        alignItems: "flex-end",
                        padding: "7px",
                        color: "white",
                        fontSize: "12px",
                        fontWeight: "bold"
                      }}
                    >
                      {name}
                    </div>
                  );
                })}
              </div>

              <span>COMBINATION {i + 1}</span>
              <strong>
                {plan.crops.map(cropName).join(" + ")}
              </strong>
            </div>
          ))}
        </div>
      ) : (
        <p className="plain-summary">No verified combinations were generated.</p>
      )}

      <p className="farmer-note">
        These are planning suggestions, not a guarantee of profit or zero loss.
        Confirm season, water, costs and local suitability before planting.
      </p>

    </section>
  );
}

function DoctorSummary({ data }) {
  if (!data) return null;
  const report = data.farmer_report || {};
  const guidance = data.natural_guidance?.recommendations || [];
  return <section className="panel farmer-results"><div className="panel-heading"><div><span className="eyebrow">CROP HEALTH SUMMARY</span><h3>{report.crop || data.crop_information?.crop || "Crop"} check-up</h3></div><span className="soft-tag">Preliminary</span></div>
    <div className="doctor-summary-grid"><div><small>Possible issue</small><p>{report.probable_disease || data.disease_analysis?.possible_matches?.[0]?.disease_name || "Not identified confidently"}</p></div><div><small>Severity</small><p>{pickText(report.severity || data.disease_analysis?.overall_severity,"Needs review")}</p></div></div>
    <h4 className="summary-subtitle">What to do now</h4><p className="plain-summary">{report.farmer_suggestion || "Monitor affected plants and ask a local agriculture expert to confirm the cause."}</p>
    {(guidance.length>0 || report.natural_method) && <><h4 className="summary-subtitle">Care guidance</h4><ul className="farmer-guidance">{(guidance.length?guidance: [report.natural_method]).slice(0,3).map((x,i)=><li key={i}>{x}</li>)}</ul></>}
    <p className="farmer-note">Do not apply manure, fertilizer or pesticide solely from an image result. Confirm crop stage, soil needs and product label first.</p>
  </section>;
}
function WeatherCard({ district, taluk }) {
  const [weather,setWeather]=useState(null), [weatherError,setWeatherError]=useState(""), [loading,setLoading]=useState(false);
  useEffect(()=>{let active=true; async function load(){setLoading(true);setWeatherError("");try{const r=await fetch(`${API}/api/weather?district=${encodeURIComponent(district)}&taluk=${encodeURIComponent(taluk)}`);const d=await readResponse(r);if(active)setWeather(d);}catch(e){if(active)setWeatherError("Weather report is temporarily unavailable. Check your internet connection.");}finally{if(active)setLoading(false);}}load();return()=>{active=false};},[district,taluk]);
  const today=weather?.daily?.[0];
  return <section className="weather-panel"><div className="weather-top"><div><span className="eyebrow light">LOCAL WEATHER WATCH</span><h3>{taluk}, {district}</h3><p>Forecast-based farm reminders</p></div><div className="weather-symbol">☀️</div></div>
    {loading?<p className="weather-message">Checking local forecast…</p>:weatherError?<p className="weather-message">{weatherError}</p>:weather?<><div className="weather-metrics"><div><small>Today</small><strong>{today?.temperature_max ?? "—"}°C</strong><span>High temperature</span></div><div><small>Rain chance</small><strong>{today?.rain_probability ?? "—"}%</strong><span>{today?.rain_mm ?? "—"} mm expected</span></div><div><small>Wind</small><strong>{weather.current?.wind_kmh ?? "—"}</strong><span>km/h</span></div></div><p className="weather-message">{weather.farm_advisory}</p><div className="forecast-strip">{(weather.daily||[]).slice(0,5).map((day,i)=><div key={day.date}><small>{i===0?"Today":day.day}</small><strong>{day.rain_probability}%</strong><span>{day.temperature_max}°C</span></div>)}</div></>:null}
  </section>;
}
function Brand(){return <div className="brand"><div className="brand-mark"><Sprout size={25}/></div><div><strong>Abhivridhi <span>Agri</span></strong><small>SMART FARMING, BETTER TOMORROWS</small></div></div>}
function App(){
  const [page,setPage]=useState("dashboard");
  const [mobileOpen,setMobileOpen]=useState(false);
  const [busy,setBusy]=useState(false);
  const [error,setError]=useState("");
  const [plannerResult,setPlannerResult]=useState(null);
  const [doctorResult,setDoctorResult]=useState(null);
  const [marketResult,setMarketResult]=useState(null);
  const [health,setHealth]=useState("Not checked");

  // Crop planner fields
  const [district,setDistrict]=useState("Mandya");
  const [taluk,setTaluk]=useState("Maddur");
  const [land,setLand]=useState("2");
  const [budget,setBudget]=useState("50000");
  const [soilType,setSoilType]=useState("Red Sandy Loam");
  const [landShape,setLandShape]=useState("regular");
  const [water,setWater]=useState("borewell");
  const [irrigation,setIrrigation]=useState("Borewell");
  const [selected,setSelected]=useState(["vegetables","fruits"]);
  const [durations,setDurations]=useState(["short_term","medium_term"]);
  const [soilFile,setSoilFile]=useState(null);
  const [landPhotos,setLandPhotos]=useState([]);

  // Crop doctor
  const [crop,setCrop]=useState("Tomato");
  const [symptoms,setSymptoms]=useState("");
  const [cropImages,setCropImages]=useState([]);

  // Market
  const [commodity,setCommodity]=useState("Tomato");
  const [marketDistrict,setMarketDistrict]=useState("Mandya");
  const [marketDate,setMarketDate]=useState("");

  const titles={dashboard:["Overview","Your farm intelligence, all in one place."],planner:["Crop planner","Explore evidence-aware crop choices for your land."],doctor:["Crop doctor","Upload crop images for disease assessment."],market:["Market intelligence","Compare available Karnataka market records."]};
  const [title,subtitle]=titles[page];

  async function checkHealth(){
    try{const r=await fetch(`${API}/health`);const d=await readResponse(r);setHealth(d.status||"Connected");setError("");}
    catch(e){setHealth("Disconnected");setError(`Cannot reach FastAPI at ${API}. Start the AI service first. ${e.message}`);}
  }
  async function submitPlanner(e){
    e.preventDefault();setBusy(true);setError("");setPlannerResult(null);
    try{
      if(!soilFile) throw new Error("Please select your soil health report PDF.");
      if(landPhotos.length>3) throw new Error("Upload at most 3 land photos.");
      const details={
        location_method:"manual",district,taluk,selected_categories:selected,
        preferred_durations:durations,land_size_acres:Number(land),
        land_area_acres:Number(land),budget:Number(budget),soil_type:soilType,
        land_shape:landShape,water_availability:water,irrigation_source:irrigation,
        crop_preferences:selected,combination_sizes:[2,3,4]
      };
      const form=new FormData();
      form.append("farmer_details",JSON.stringify(details));
      form.append("soil_report",soilFile);
      landPhotos.forEach(f=>form.append("land_photos",f));
      const response=await fetch(`${API}/api/crop-planner`,{method:"POST",body:form});
      setPlannerResult(await readResponse(response));
    }catch(e){setError(e.message||"Crop planning failed.");}
    finally{setBusy(false);}
  }
  async function submitDoctor(e){
    e.preventDefault();setBusy(true);setError("");setDoctorResult(null);
    try{
      if(cropImages.length<1||cropImages.length>3) throw new Error("Upload 1 to 3 crop photographs.");
      const form=new FormData();form.append("crop_name",crop);form.append("symptoms",symptoms);
      cropImages.forEach(f=>form.append("images",f));
      const response=await fetch(`${API}/api/crop-doctor`,{method:"POST",body:form});
      setDoctorResult(await readResponse(response));
    }catch(e){setError(e.message||"Disease analysis failed.");}
    finally{setBusy(false);}
  }
  async function submitMarket(e){
    e.preventDefault();setBusy(true);setError("");setMarketResult(null);
    try{
      const response=await fetch(`${API}/api/market-intelligence`,{
        method:"POST",headers:{"Content-Type":"application/json"},
        body:JSON.stringify({commodity,farmer_district:marketDistrict,requested_date:marketDate||null,refresh_api:false})
      });
      setMarketResult(await readResponse(response));
    }catch(e){setError(e.message||"Market lookup failed.");}
    finally{setBusy(false);}
  }
  const nav=[["dashboard","Overview",Home],["planner","Crop planner",Sprout],["doctor","Crop doctor",Stethoscope],["market","Market intelligence",BarChart3]];
  return <div className="app-shell">
    {mobileOpen&&<div className="mobile-scrim" onClick={()=>setMobileOpen(false)}/>}
    <aside className={`sidebar ${mobileOpen?"sidebar-open":""}`}>
      <div className="sidebar-brand"><Brand/><button className="icon-button mobile-close" onClick={()=>setMobileOpen(false)}><X/></button></div>
      <div className="workspace-label">WORKSPACE</div>
      <nav className="side-nav">{nav.map(([id,label,Icon])=><button key={id} className={`nav-link ${page===id?"active":""}`} onClick={()=>{setPage(id);setMobileOpen(false);setError("");}}><Icon size={18}/><span>{label}</span></button>)}</nav>
      <div className="sidebar-bottom"><div className="help-card"><div className="help-icon"><MessageCircle size={17}/></div><strong>Need a hand?</strong><p>Use the crop doctor or market tools for farm decision support.</p><button onClick={()=>setPage("doctor")}>Talk to assistant <ArrowRight size={14}/></button></div><button className="nav-link muted-link"><Settings size={18}/><span>Settings</span></button><div className="profile"><div className="avatar">F</div><div><strong>Farmer workspace</strong><small>Karnataka, India</small></div></div></div>
    </aside>
    <main className="main-area">
      <header className="topbar"><button className="icon-button mobile-menu" onClick={()=>setMobileOpen(true)}><Menu/></button><div className="page-heading"><h1>{title}</h1><p>{subtitle}</p></div><div className="top-actions"><button className="soft-tag" onClick={checkHealth}>API: {health}</button></div></header>
      {error&&<div className="market-alert" style={{margin:"18px 24px",color:"#9b342b"}}><strong>Problem:</strong> {error}</div>}
      {page==="dashboard"&&<div className="page-content">
        <section className="welcome-banner"><div className="welcome-copy"><div className="eyebrow light">YOUR FARM, YOUR FUTURE</div><h2>Grow smarter.<br/><em>Harvest better.</em></h2><p>Connect your farm information with crop planning, crop health and market intelligence.</p><button className="btn btn-light" onClick={()=>setPage("planner")}>Plan your crops <ArrowRight size={16}/></button></div><div className="banner-stamp"><ShieldCheck/> Karnataka-first farm insights</div></section>
        <WeatherCard district={district} taluk={taluk}/>
        <div className="stats-grid"><div className="stat-card"><div className="stat-icon mint"><Sprout/></div><div className="stat-label">Crop planning</div><div className="stat-value">Agent 1 + 2</div><div className="stat-foot">Soil analysis and crop combinations</div></div><div className="stat-card"><div className="stat-icon peach"><Stethoscope/></div><div className="stat-label">Crop health</div><div className="stat-value">Agent 3</div><div className="stat-foot">Image-based preliminary assessment</div></div><div className="stat-card"><div className="stat-icon lavender"><TrendingUp/></div><div className="stat-label">Market intelligence</div><div className="stat-value">Agent 4</div><div className="stat-foot">Historical records when available</div></div></div>
        <div className="dashboard-grid"><section className="panel quick-panel"><h3>Start here</h3><div className="quick-actions"><button onClick={()=>setPage("planner")}><Sprout/><span><strong>Plan suitable crops</strong><small>Upload soil report and farm details</small></span><ArrowRight/></button><button onClick={()=>setPage("doctor")}><Stethoscope/><span><strong>Check crop disease</strong><small>Upload up to three crop images</small></span><ArrowRight/></button><button onClick={()=>setPage("market")}><BarChart3/><span><strong>Check market prices</strong><small>Search imported market records</small></span><ArrowRight/></button></div></section></div>
      </div>}
      {page==="planner"&&<div className="page-content">
        <div className="module-intro"><div className="module-icon green-module"><Sprout/></div><div><div className="eyebrow">AGENT 01 → AGENT 02</div><h2>Find crops that fit your farm.</h2><p>Soil report and farmer preferences are passed through the existing two-agent pipeline.</p></div></div>
        <div className="planner-layout"><form className="panel form-panel" onSubmit={submitPlanner}>
          <div className="panel-heading"><div><h3>Farm details</h3><p>Complete the fields and attach your soil report.</p></div></div>
          <label>District *<select value={district} onChange={e=>setDistrict(e.target.value)}>{["Mandya","Mysuru","Ramanagara","Hassan","Kolar","Belagavi","Dharwad","Shivamogga","Tumakuru","Bengaluru Rural"].map(v=><option key={v}>{v}</option>)}</select></label>
          <label>Taluk *<input required value={taluk} onChange={e=>setTaluk(e.target.value)}/></label>
          <div className="form-two"><label>Land size (acres) *<input required type="number" min="0.1" step="0.1" value={land} onChange={e=>setLand(e.target.value)}/></label><label>Available budget (₹) *<input required type="number" min="0" value={budget} onChange={e=>setBudget(e.target.value)}/></label></div>
          <label>Soil type (as shown in report)<input value={soilType} onChange={e=>setSoilType(e.target.value)}/></label>
          <label>Land shape<select value={landShape} onChange={e=>setLandShape(e.target.value)}><option value="regular">Regular</option><option value="irregular">Irregular</option><option value="sloping">Sloping</option><option value="terraced">Terraced</option><option value="other">Other</option></select></label>
          <label>Crop preferences * <small>Select all that apply</small></label><div className="choice-grid">{categories.map(([label,val])=><button type="button" key={val} className={`choice ${selected.includes(val)?"selected":""}`} onClick={()=>setSelected(old=>old.includes(val)?old.filter(x=>x!==val):(old.length<3?[...old,val]:old))}>{label}</button>)}</div>
          <label>Preferred crop duration</label><div className="choice-grid">{[["Short term","short_term"],["Medium term","medium_term"],["Long term","long_term"],["Perennial","perennial"]].map(([label,val])=><button type="button" key={val} className={`choice ${durations.includes(val)?"selected":""}`} onClick={()=>setDurations(old=>old.includes(val)?old.filter(x=>x!==val):[...old,val])}>{label}</button>)}</div>
          <label>Water availability<select value={water} onChange={e=>setWater(e.target.value)}>{[["Rainfed","rainfed"],["Borewell","borewell"],["Open well","open_well"],["Canal","canal"],["Multiple sources","multiple_sources"],["Limited","limited"],["Other","other"]].map(([a,b])=><option value={b} key={b}>{a}</option>)}</select></label>
          <label>Irrigation source<input value={irrigation} onChange={e=>setIrrigation(e.target.value)}/></label>
          <label>Soil health card PDF * <input required type="file" accept="application/pdf,.pdf" onChange={e=>setSoilFile(e.target.files?.[0]||null)}/></label>
          <label>Land photos (optional, max 3)<input type="file" accept="image/png,image/jpeg,image/webp" multiple onChange={e=>setLandPhotos(Array.from(e.target.files||[]).slice(0,3))}/></label>
          <button className="btn btn-primary full-btn" disabled={busy||selected.length===0||durations.length===0}>{busy?"Running Agent 1 and Agent 2…":"Explore crop options"} <ArrowRight size={16}/></button>
          <p className="demo-notice">Select 2 or 3 crop categories. This may take a few minutes because the local AI model analyses the soil report. Do not refresh while it runs.</p>
        </form></div>
        <CropSummary data={plannerResult}/>
      </div>}
      {page==="doctor"&&<div className="page-content">
        <div className="module-intro"><div className="module-icon orange-module"><Stethoscope/></div><div><div className="eyebrow">AGENT 03 · CROP DISEASE INTELLIGENCE</div><h2>Understand what may be affecting your crop.</h2><p>Gemini vision analysis with crop-specific disease knowledge and cautious treatment guidance.</p></div></div>
        <div className="doctor-layout"><form className="panel form-panel" onSubmit={submitDoctor}><label>Crop name *<input required value={crop} onChange={e=>setCrop(e.target.value)} placeholder="e.g. Tomato, Ragi, Paddy"/></label><label>Crop photographs * <small>1 to 3 JPG, PNG or WEBP images</small><input required type="file" accept="image/jpeg,image/png,image/webp" multiple onChange={e=>setCropImages(Array.from(e.target.files||[]).slice(0,3))}/></label>{cropImages.length>0&&<p className="demo-notice">{cropImages.length} image(s) selected</p>}<label>What symptoms do you see?<textarea rows="4" value={symptoms} onChange={e=>setSymptoms(e.target.value)} placeholder="Yellow spots, leaf curling, wilting…"/></label><button className="btn btn-primary full-btn" disabled={busy}>{busy?"Analysing crop images…":"Analyse crop health"} <ArrowRight size={16}/></button><p className="demo-notice">Preliminary AI assessment only. Confirm serious or uncertain cases with a KVK/agriculture officer. Follow pesticide labels.</p></form></div>
        <DoctorSummary data={doctorResult}/>
      </div>}
      {page==="market"&&<div className="page-content">
        <div className="module-intro"><div className="module-icon purple-module"><BarChart3/></div><div><div className="eyebrow">AGENT 04 · MARKET & PROFIT STRATEGIST</div><h2>Make informed selling decisions.</h2><p>Compare actual imported APMC records where available. This does not imply live market prices.</p></div></div>
        <form className="panel form-panel" onSubmit={submitMarket}><label>Commodity / crop *<input required value={commodity} onChange={e=>setCommodity(e.target.value)} placeholder="e.g. Tomato, Cucumber, Ragi"/></label><label>Farmer district *<input required value={marketDistrict} onChange={e=>setMarketDistrict(e.target.value)}/></label><label>Requested date (optional)<input type="date" value={marketDate} onChange={e=>setMarketDate(e.target.value)}/></label><button className="btn btn-primary full-btn" disabled={busy}>{busy?"Checking available market records…":"Compare market records"} <Search size={16}/></button><p className="demo-notice">If no record exists for the requested date, the agent may report the latest earlier available observation. Always check the returned date.</p></form>
        <section className="panel farmer-results"><div className="panel-heading"><h3>Market summary</h3><span className="soft-tag">Source dates matter</span></div><p className="plain-summary">{marketResult?.message || marketResult?.summary || "Market records received. Check the observation date and market location before making a selling decision."}</p><p className="farmer-note">Prices are only as current as the source records returned. Compare transport costs and local buyer offers.</p></section>
      </div>}
      <footer className="footer"><span>© 2026 Abhivridhi Agri</span><span>Decision support · Not a guarantee of profit or zero loss <Leaf size={13}/></span></footer>
    </main>
  </div>;
}
export default App;
