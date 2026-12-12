import { useEffect, useMemo, useState } from "react";
import {
  Activity, AlertTriangle, ArrowRight, ArrowUpRight, BarChart3,
  CalendarDays, CheckCircle2, ChevronRight, CloudSun,
  ExternalLink, Globe2, Home, Leaf, Loader2, MapPin, Menu,
  MessageCircle, RefreshCw, Search, ShieldCheck, Sprout, Stethoscope,
  TrendingUp, UploadCloud, X
} from "lucide-react";
import {
  Area, AreaChart, Bar, BarChart, CartesianGrid, ResponsiveContainer,
  Tooltip, XAxis, YAxis
} from "recharts";
import "./App.css";

const API_BASE = (import.meta.env.VITE_API_BASE_URL || "http://localhost:8000").replace(/\/$/, "");
const CURRENT_YEAR = new Intl.DateTimeFormat("en-IN", { timeZone: "Asia/Kolkata", year: "numeric" }).format(new Date());

const CATEGORY_OPTIONS = [
  { key: "vegetables", label: "Vegetables" },
  { key: "fruits", label: "Fruits" },
  { key: "grains_and_millets", label: "Grains & Millets" },
  { key: "pulses", label: "Pulses" },
  { key: "oilseeds", label: "Oilseeds" },
  { key: "spices", label: "Spices" },
  { key: "plantation_crops", label: "Plantation Crops" },
  { key: "commercial_crops", label: "Commercial Crops" },
  { key: "flowers", label: "Flowers" },
  { key: "fodder_crops", label: "Fodder Crops" },
];

const FALLBACK_DISTRICTS = {
  Mandya: ["Maddur", "Mandya", "Malavalli", "Nagamangala", "Pandavapura", "Srirangapatna", "K.R. Pet"],
  Mysuru: ["Mysuru", "H.D. Kote", "Hunsur", "K.R. Nagar", "Nanjangud", "Periyapatna", "T. Narasipur"],
  Kolar: ["Bangarpet", "Kolar", "Malur", "Mulbagal", "Srinivaspura"],
  Belagavi: ["Athani", "Bailhongal", "Belagavi", "Chikkodi", "Gokak", "Hukkeri", "Khanapur", "Raibag", "Ramdurg", "Soundatti"],
  Dharwad: ["Dharwad", "Hubli", "Kalghatgi", "Kundgol", "Navalgund"],
  Hassan: ["Alur", "Arasikere", "Arkalgud", "Belur", "Channarayapatna", "Hassan", "Holenarasipura", "Sakleshpur"],
  Ramanagara: ["Channapatna", "Kanakapura", "Magadi", "Ramanagara"],
  Shivamogga: ["Bhadravathi", "Hosanagar", "Sagar", "Shikaripur", "Shivamogga", "Sorab", "Thirthahalli"],
};

function formatIstNow() {
  const now = new Date();
  const dateStr = new Intl.DateTimeFormat("en-IN", {
    timeZone: "Asia/Kolkata",
    day: "2-digit",
    month: "long",
    year: "numeric",
  }).format(now);
  const timeStr = new Intl.DateTimeFormat("en-IN", {
    timeZone: "Asia/Kolkata",
    hour: "2-digit",
    minute: "2-digit",
    hour12: true,
  }).format(now);
  const hour24 = Number(
    new Intl.DateTimeFormat("en-GB", {
      timeZone: "Asia/Kolkata",
      hour: "2-digit",
      hour12: false,
    }).format(now)
  );
  const greeting =
    hour24 < 12 ? "Good morning" : hour24 < 17 ? "Good afternoon" : "Good evening";
  return { dateStr, timeStr, greeting };
}

function formatINR(value) {
  if (value === null || value === undefined || Number.isNaN(Number(value))) return "N/A";
  return `₹${Number(value).toLocaleString("en-IN")}`;
}

function Brand() {
  return (
    <div className="brand">
      <div className="brand-mark"><Sprout size={25} strokeWidth={2.4} /></div>
      <div>
        <strong>Abhivridhi <span>Agri</span></strong>
        <small>AGRIWISE KARNATAKA PLATFORM</small>
      </div>
    </div>
  );
}

function Sidebar({ page, setPage, mobileOpen, setMobileOpen, apiStatus }) {
  const nav = [
    { id: "dashboard", label: "Overview & Weather", icon: Home },
    { id: "planner", label: "Crop Planner (Agents 1 & 2)", icon: Sprout },
    { id: "doctor", label: "Crop Doctor (Agent 3)", icon: Stethoscope },
    { id: "market", label: "Market & Schemes (Agent 4)", icon: BarChart3 },
  ];
  return (
    <>
      {mobileOpen && <div className="mobile-scrim" onClick={() => setMobileOpen(false)} />}
      <aside className={`sidebar ${mobileOpen ? "sidebar-open" : ""}`}>
        <div className="sidebar-brand">
          <Brand />
          <button className="icon-button mobile-close" onClick={() => setMobileOpen(false)} aria-label="Close menu"><X /></button>
        </div>
        <div className="workspace-label">WORKSPACE</div>
        <nav className="side-nav">
          {nav.map(({ id, label, icon: Icon }) => (
            <button
              key={id}
              className={`nav-link ${page === id ? "active" : ""}`}
              onClick={() => { setPage(id); setMobileOpen(false); }}
            >
              <Icon size={18} /><span>{label}</span>{page === id && <span className="nav-active-dot" />}
            </button>
          ))}
        </nav>
        <div className="sidebar-bottom">
          <div className="help-card">
            <div className="help-icon"><MessageCircle size={17} /></div>
            <strong>Crop health check</strong>
            <p>Upload up to 3 leaf photos for AI-assisted disease triage and safe care steps.</p>
            <button onClick={() => { setPage("doctor"); setMobileOpen(false); }}>
              Open Crop Doctor <ArrowRight size={14} />
            </button>
          </div>
          <div className="profile">
            <div className="avatar">F</div>
            <div>
              <strong>Karnataka Farmer</strong>
              <small>{apiStatus.ok ? "AI Backend Connected" : "Checking Backend..."}</small>
            </div>
          </div>
        </div>
      </aside>
    </>
  );
}

function Header({ title, subtitle, setMobileOpen, district, setDistrict, districts, apiStatus, onRefreshHealth }) {
  return (
    <header className="topbar">
      <button className="icon-button mobile-menu" onClick={() => setMobileOpen(true)} aria-label="Open menu"><Menu /></button>
      <div className="page-heading">
        <h1>{title}</h1>
        <p>{subtitle}</p>
      </div>
      <div className="top-actions">
        <div className="location-chip">
          <Globe2 size={15} />
          <select
            aria-label="Select Karnataka district"
            className="top-select"
            value={district}
            onChange={(e) => setDistrict(e.target.value)}
          >
            {Object.keys(districts).map((d) => (
              <option key={d} value={d}>{d}</option>
            ))}
          </select>
        </div>
        <button
          type="button"
          className={`api-badge ${apiStatus.ok ? "ok" : "err"}`}
          onClick={onRefreshHealth}
          title="Check backend API status"
        >
          {apiStatus.loading ? <Loader2 size={13} /> : <Activity size={13} />}
          {apiStatus.ok ? "API Connected" : "API Offline"}
        </button>
        <div className="top-avatar" title="Karnataka Workspace">KA</div>
      </div>
    </header>
  );
}

function StatCard({ label, value, detail, icon: Icon, color, trend }) {
  return (
    <div className="stat-card">
      <div className={`stat-icon ${color}`}><Icon size={19} /></div>
      <div className="stat-label">{label}</div>
      <div className="stat-value">{value}</div>
      <div className="stat-foot">
        {trend && (
          <span className={trend === "up" ? "positive" : "neutral"}>
            {trend === "up" ? <ArrowUpRight size={14} /> : <Activity size={14} />} {detail}
          </span>
        )}
        {!trend && <span>{detail}</span>}
      </div>
    </div>
  );
}

function Dashboard({
  setPage,
  district,
  setDistrict,
  taluk,
  setTaluk,
  districts,
  weather,
  weatherLoading,
  weatherError,
  onFetchWeather,
  onUseGps,
  gpsStatus,
  marketSummary,
  plannerResult,
  meta,
}) {
  const [{ dateStr, timeStr, greeting }, setClock] = useState(formatIstNow);

  useEffect(() => {
    const id = setInterval(() => setClock(formatIstNow()), 30000);
    return () => clearInterval(id);
  }, []);

  const topChartData = useMemo(() => {
    const recs = marketSummary?.records || [];
    const byCrop = new Map();
    for (const r of recs) {
      if (!byCrop.has(r.commodity)) {
        byCrop.set(r.commodity, { name: r.commodity, sum: 0, count: 0 });
      }
      const entry = byCrop.get(r.commodity);
      entry.sum += Number(r.modal_price || 0);
      entry.count += 1;
    }
    return Array.from(byCrop.values())
      .slice(0, 7)
      .map((item) => ({
        crop: item.name.length > 10 ? item.name.slice(0, 10) + "…" : item.name,
        avgModal: Math.round(item.sum / item.count),
      }));
  }, [marketSummary]);

  const hourlyRainData = useMemo(() => {
    return (weather?.hourly_forecast_24h || []).slice(0, 12).map((h) => ({
      hour: String(h.time || "").slice(11, 16),
      rainProb: h.precipitation_probability ?? 0,
      rainMm: h.precipitation_mm ?? 0,
    }));
  }, [weather]);

  const taluks = districts[district] || [];
  const cur = weather?.current_observed;
  const soilProvided = plannerResult?.soil_and_land_analysis?.soil_data_provided;
  const soilPh = plannerResult?.soil_and_land_analysis?.soil_analysis?.soil_measurements?.ph?.value;

  return (
    <div className="page-content">
      <section className="welcome-banner">
        <div className="welcome-copy">
          <div className="eyebrow light"><span /> KARNATAKA SMART AGRICULTURE</div>
          <h2>Grow smarter.<br /><em>Harvest better.</em></h2>
          <p>
            Integrated soil report extraction, {meta?.total_unique_crops || 164}-crop combination planning,
            crop disease vision triage, AGMARKNET market insights, and Open-Meteo weather.
          </p>
          <button className="btn btn-light" onClick={() => setPage("planner")}>
            Open Crop Planner <ArrowRight size={16} />
          </button>
        </div>
        <div className="welcome-art" aria-hidden="true">
          <div className="sun-disc" /><div className="hill hill-back" /><div className="hill hill-front" />
          <div className="plant plant-one"><Sprout /></div>
          <div className="plant plant-two"><Sprout /></div>
          <div className="plant plant-three"><Sprout /></div>
        </div>
        <div className="banner-stamp"><ShieldCheck size={17} /> Verified source &amp; risk-aware advice</div>
      </section>

      <div className="section-title-row">
        <div>
          <div className="eyebrow">YOUR FARM AT A GLANCE</div>
          <h2>{greeting}, farmer</h2>
          <p>Live IST clock &amp; connected Karnataka agricultural workspace.</p>
        </div>
        <div className="date-pill">
          <CalendarDays size={15} /> {dateStr} · {timeStr} IST
        </div>
      </div>

      <div className="stats-grid">
        <StatCard
          label="Supported crops"
          value={String(meta?.total_unique_crops || 164)}
          detail={`${meta?.crop_categories?.length || 11} agricultural categories`}
          icon={Sprout}
          color="mint"
          trend="up"
        />
        <StatCard
          label="Market observations"
          value={marketSummary?.record_count ? String(marketSummary.record_count) : "Unavailable"}
          detail={
            marketSummary?.latest_date
              ? `${marketSummary.crop_count} crops · latest ${marketSummary.latest_date}`
              : "Check Market Intelligence"
          }
          icon={TrendingUp}
          color="lavender"
        />
        <StatCard
          label="Soil &amp; land status"
          value={
            plannerResult
              ? soilProvided
                ? `pH ${soilPh ?? "Read"}`
                : "Planned (No SHC)"
              : "Not assessed"
          }
          detail={
            plannerResult
              ? `${plannerResult.crop_planner?.five_alternative_plans?.length || 0} plans generated`
              : "Upload Soil PDF or plan crops"
          }
          icon={Activity}
          color="peach"
        />
        <StatCard
          label="Current weather"
          value={cur?.temperature_c !== undefined && cur?.temperature_c !== null ? `${cur.temperature_c}°C` : "Check"}
          detail={cur ? `${cur.condition} · ${weather?.location?.resolved_name || district}` : "Select location or GPS"}
          icon={CloudSun}
          color="sky"
        />
      </div>

      {/* Real Weather & Farm Advisory Panel */}
      <section className="panel weather-panel">
        <div className="panel-heading">
          <div>
            <div className="eyebrow">OPEN-METEO REAL-TIME WEATHER &amp; 7-DAY FORECAST</div>
            <h3>Agricultural Weather Outlook — {weather?.location?.resolved_name || `${taluk ? `${taluk}, ` : ""}${district}`}</h3>
            <p>
              Distinguishes current conditions from model forecasts ({weather?.timezone || "Asia/Kolkata"}).
              {gpsStatus ? ` · ${gpsStatus}` : ""}
            </p>
          </div>
          <div className="inline-controls">
            <select
              aria-label="Weather District"
              className="top-select"
              value={district}
              onChange={(e) => {
                const nextD = e.target.value;
                setDistrict(nextD);
                const nextTs = districts[nextD] || [];
                const nextT = nextTs[0] || "";
                setTaluk(nextT);
                onFetchWeather({ district: nextD, taluk: nextT });
              }}
            >
              {Object.keys(districts).map((d) => <option key={d} value={d}>{d}</option>)}
            </select>
            {taluks.length > 0 && (
              <select
                aria-label="Weather Taluk"
                className="top-select"
                value={taluk}
                onChange={(e) => {
                  setTaluk(e.target.value);
                  onFetchWeather({ district, taluk: e.target.value });
                }}
              >
                {taluks.map((t) => <option key={t} value={t}>{t}</option>)}
              </select>
            )}
            <button type="button" className="btn btn-secondary btn-sm" onClick={onUseGps}>
              <MapPin size={14} /> Use GPS
            </button>
            <button
              type="button"
              className="btn btn-secondary btn-sm"
              onClick={() => onFetchWeather({ district, taluk })}
              disabled={weatherLoading}
            >
              <RefreshCw size={14} /> {weatherLoading ? "Updating..." : "Refresh"}
            </button>
          </div>
        </div>

        {weatherError && (
          <div className="error-banner">
            <AlertTriangle size={16} />
            <span>{weatherError}</span>
          </div>
        )}

        {weather?.success && cur && (
          <>
            <div className="weather-top">
              <div className="weather-now">
                <span className="soft-tag">{cur.data_type}</span>
                <div className="weather-temp-row" style={{ marginTop: 10 }}>
                  <strong>{cur.temperature_c}°C</strong>
                  <span>{cur.condition} (Feels like {cur.feels_like_c}°C)</span>
                </div>
                <div className="weather-metrics">
                  <div><span>Humidity</span><b>{cur.humidity_pct}%</b></div>
                  <div><span>Wind Speed</span><b>{cur.wind_speed_kmh} km/h</b></div>
                  <div><span>Current Rain</span><b>{cur.precipitation_mm} mm</b></div>
                </div>
              </div>

              <div>
                <div className="eyebrow" style={{ marginBottom: 6 }}>NEXT 12 HOURS RAIN PROBABILITY (%)</div>
                <div style={{ height: 150 }}>
                  <ResponsiveContainer width="100%" height="100%">
                    <AreaChart data={hourlyRainData} margin={{ top: 8, right: 8, left: -20, bottom: 0 }}>
                      <defs>
                        <linearGradient id="rainFill" x1="0" y1="0" x2="0" y2="1">
                          <stop offset="0%" stopColor="#4c8fb5" stopOpacity={0.28} />
                          <stop offset="100%" stopColor="#4c8fb5" stopOpacity={0} />
                        </linearGradient>
                      </defs>
                      <CartesianGrid stroke="#edf1eb" vertical={false} />
                      <XAxis dataKey="hour" tick={{ fill: "#839186", fontSize: 10 }} axisLine={false} tickLine={false} />
                      <YAxis domain={[0, 100]} tick={{ fill: "#839186", fontSize: 10 }} axisLine={false} tickLine={false} />
                      <Tooltip formatter={(val, name) => [name === "rainProb" ? `${val}%` : `${val} mm`, name === "rainProb" ? "Rain probability" : "Expected rain"]} />
                      <Area type="monotone" dataKey="rainProb" stroke="#3b7da3" strokeWidth={2} fill="url(#rainFill)" />
                    </AreaChart>
                  </ResponsiveContainer>
                </div>
              </div>
            </div>

            <div className="forecast-strip">
              {(weather.daily_forecast_7d || []).map((d) => (
                <div className="forecast-day" key={d.date}>
                  <strong>{d.date.slice(5)}</strong>
                  <span>{d.condition}</span>
                  <div style={{ marginTop: 4, fontWeight: 700, color: "#2b4d37" }}>
                    {d.temp_max_c}° / {d.temp_min_c}°C
                  </div>
                  <span>Rain: {d.precipitation_sum_mm} mm ({d.precipitation_probability_max}%)</span>
                </div>
              ))}
            </div>

            <div className="advisory-list">
              {(weather.agricultural_advisories || []).map((adv, idx) => (
                <div key={idx} className={`advisory-item ${adv.level}`}>
                  <strong>{adv.topic}</strong>
                  <span>{adv.message}</span>
                </div>
              ))}
            </div>
            <p className="table-foot">{weather.forecast_disclaimer}</p>
          </>
        )}
      </section>

      <div className="dashboard-grid">
        <section className="panel chart-panel">
          <div className="panel-heading">
            <div>
              <div className="eyebrow">VERIFIED MARKET SNAPSHOT</div>
              <h3>Observed Karnataka modal prices (₹/quintal)</h3>
            </div>
            <span className="soft-tag">
              {marketSummary?.latest_date ? `Latest: ${marketSummary.latest_date}` : "No data"}
            </span>
          </div>
          <div className="chart-wrap" style={{ height: 185, marginTop: 14 }}>
            {topChartData.length > 0 ? (
              <ResponsiveContainer width="100%" height="100%">
                <BarChart data={topChartData} margin={{ top: 8, right: 8, left: -12, bottom: 0 }}>
                  <CartesianGrid stroke="#edf1eb" vertical={false} />
                  <XAxis dataKey="crop" tick={{ fill: "#7e8d81", fontSize: 10 }} axisLine={false} tickLine={false} />
                  <YAxis tick={{ fill: "#7e8d81", fontSize: 10 }} axisLine={false} tickLine={false} />
                  <Tooltip formatter={(v) => [`₹${v}/qtl`, "Avg observed modal price"]} />
                  <Bar dataKey="avgModal" fill="#3b7d56" radius={[6, 6, 0, 0]} />
                </BarChart>
              </ResponsiveContainer>
            ) : (
              <div className="empty-state">Connect backend to view verified Karnataka APMC observations.</div>
            )}
          </div>
          <p className="table-foot">{marketSummary?.disclaimer || "Historical observations shown with explicit source dates."}</p>
        </section>

        <section className="panel quick-panel">
          <div className="panel-heading">
            <div>
              <div className="eyebrow">COORDINATED AI AGENTS</div>
              <h3>Start a farming workflow</h3>
            </div>
          </div>
          <div className="quick-actions">
            <button onClick={() => setPage("planner")}>
              <span className="quick-icon q-green"><Sprout /></span>
              <span><strong>Agent 1 &amp; 2 · Plan 5 crop combinations</strong><small>Soil PDF, up to 3 land photos, area &amp; budget</small></span>
              <ChevronRight />
            </button>
            <button onClick={() => setPage("doctor")}>
              <span className="quick-icon q-orange"><Stethoscope /></span>
              <span><strong>Agent 3 · Diagnose crop symptoms</strong><small>Up to 3 leaf photos, natural &amp; verified chemical advice</small></span>
              <ChevronRight />
            </button>
            <button onClick={() => setPage("market")}>
              <span className="quick-icon q-purple"><BarChart3 /></span>
              <span><strong>Agent 4 · Market &amp; government schemes</strong><small>AGMARKNET prices, strategy &amp; Karnataka schemes</small></span>
              <ChevronRight />
            </button>
          </div>
        </section>
      </div>

      <div className="info-strip">
        <div className="info-symbol"><ShieldCheck size={20} /></div>
        <div>
          <strong>Transparency &amp; Risk-Aware Guidance</strong>
          <p>
            AgriWise separates verified agricultural records from AI interpretations and never promises zero loss or fixed yields.
          </p>
        </div>
      </div>
    </div>
  );
}

function CropPlanner({ district, setDistrict, taluk, setTaluk, districts, plannerResult, setPlannerResult }) {
  const [landArea, setLandArea] = useState("2.5");
  const [landUnit, setLandUnit] = useState("acres");
  const [landShape, setLandShape] = useState("regular");
  const [landDimensions, setLandDimensions] = useState("");
  const [selectedCategories, setSelectedCategories] = useState(["vegetables", "pulses"]);
  const [budget, setBudget] = useState("75000");
  const [waterAvailability, setWaterAvailability] = useState("medium");
  const [irrigationSource, setIrrigationSource] = useState("Borewell");
  const [soilType, setSoilType] = useState("");
  const [previousCrop, setPreviousCrop] = useState("");
  const [soilPdf, setSoilPdf] = useState(null);
  const [landPhotos, setLandPhotos] = useState([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  const taluks = districts[district] || [];

  const toggleCategory = (catKey) => {
    setSelectedCategories((prev) => {
      if (prev.includes(catKey)) {
        return prev.filter((c) => c !== catKey);
      }
      if (prev.length >= 3) {
        return [...prev.slice(1), catKey];
      }
      return [...prev, catKey];
    });
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    setError("");
    if (selectedCategories.length < 2 || selectedCategories.length > 3) {
      setError("Please select 2 or 3 crop preference categories.");
      return;
    }
    if (!landArea || Number(landArea) <= 0) {
      setError("Please enter a valid positive land area.");
      return;
    }

    const fd = new FormData();
    fd.append("district", district);
    if (taluk) fd.append("taluk", taluk);
    fd.append("land_area", String(landArea));
    fd.append("land_unit", landUnit);
    fd.append("land_shape", landShape);
    if (landDimensions.trim()) fd.append("land_dimensions", landDimensions.trim());
    fd.append("selected_categories", JSON.stringify(selectedCategories));
    if (budget !== "") fd.append("budget", String(budget));
    fd.append("water_availability", waterAvailability);
    fd.append("irrigation_source", irrigationSource);
    if (soilType.trim()) fd.append("soil_type", soilType.trim());
    if (previousCrop.trim()) fd.append("previous_crop", previousCrop.trim());
    if (soilPdf) fd.append("soil_report", soilPdf);
    for (const photo of landPhotos.slice(0, 3)) {
      fd.append("land_photos", photo);
    }

    setLoading(true);
    try {
      const resp = await fetch(`${API_BASE}/api/crop-planner`, { method: "POST", body: fd });
      const data = await resp.json();
      if (!resp.ok) {
        throw new Error(data.detail || "Crop planner request failed.");
      }
      setPlannerResult(data);
    } catch (err) {
      setError(err.message || "Could not connect to AgriWise Crop Planner backend.");
    } finally {
      setLoading(false);
    }
  };

  const soilData = plannerResult?.soil_and_land_analysis;
  const measurements = soilData?.soil_analysis?.soil_measurements || {};
  const ratings = soilData?.soil_analysis?.laboratory_ratings || {};
  const fivePlans = plannerResult?.crop_planner?.five_alternative_plans || [];

  return (
    <div className="page-content">
      <div className="module-intro">
        <div className="module-icon green-module"><Sprout size={23} /></div>
        <div>
          <div className="eyebrow">AGENTS 1 &amp; 2 · SOIL, LAND &amp; MULTI-CROP PLANNER</div>
          <h2>Five risk-aware crop plans for your farm.</h2>
          <p>Coordinates Location &amp; Weather, Soil/Land Analysis (Agent 2), Crop Planner (Agent 1), and Market Intelligence (Agent 4).</p>
        </div>
      </div>

      <div className="planner-layout">
        <form className="panel form-panel" onSubmit={handleSubmit}>
          <div className="panel-heading">
            <div><h3>Farm details &amp; optional uploads</h3><p>Only district, land size, and 2–3 categories are required.</p></div>
            <span className="step-count">164 Crops</span>
          </div>

          <div className="form-two">
            <label>District <span>*</span>
              <select
                value={district}
                onChange={(e) => {
                  const d = e.target.value;
                  setDistrict(d);
                  setTaluk((districts[d] || [])[0] || "");
                }}
              >
                {Object.keys(districts).map((d) => <option key={d} value={d}>{d}</option>)}
              </select>
            </label>
            <label>Taluk
              {taluks.length > 0 ? (
                <select value={taluk} onChange={(e) => setTaluk(e.target.value)}>
                  <option value="">Select taluk (optional)</option>
                  {taluks.map((t) => <option key={t} value={t}>{t}</option>)}
                </select>
              ) : (
                <input type="text" placeholder="Enter taluk (optional)" value={taluk} onChange={(e) => setTaluk(e.target.value)} />
              )}
            </label>
          </div>

          <div className="form-two">
            <label>Land area <span>*</span>
              <input type="number" min="0.1" step="0.1" value={landArea} onChange={(e) => setLandArea(e.target.value)} required />
            </label>
            <label>Area unit
              <select value={landUnit} onChange={(e) => setLandUnit(e.target.value)}>
                <option value="acres">Acres</option>
                <option value="guntas">Guntas (40 guntas = 1 acre)</option>
              </select>
            </label>
          </div>

          <div className="form-two">
            <label>Land shape
              <select value={landShape} onChange={(e) => setLandShape(e.target.value)}>
                <option value="regular">Regular / Flat</option>
                <option value="irregular">Irregular</option>
                <option value="sloping">Sloping</option>
                <option value="terraced">Terraced</option>
                <option value="other">Other</option>
              </select>
            </label>
            <label>Approx. dimensions <small>(optional)</small>
              <input type="text" placeholder="e.g. 200 ft × 150 ft" value={landDimensions} onChange={(e) => setLandDimensions(e.target.value)} />
            </label>
          </div>

          <label>Select 2 or 3 crop preference categories <span>*</span> ({selectedCategories.length}/3 selected)</label>
          <div className="choice-grid">
            {CATEGORY_OPTIONS.map((cat) => (
              <button
                type="button"
                key={cat.key}
                className={`choice ${selectedCategories.includes(cat.key) ? "selected" : ""}`}
                onClick={() => toggleCategory(cat.key)}
              >
                {cat.label}
              </button>
            ))}
          </div>

          <div className="form-two">
            <label>Total budget (₹)
              <input type="number" min="0" placeholder="e.g. 75000" value={budget} onChange={(e) => setBudget(e.target.value)} />
            </label>
            <label>Water availability
              <select value={waterAvailability} onChange={(e) => setWaterAvailability(e.target.value)}>
                <option value="high">High / Assured irrigation</option>
                <option value="medium">Moderate</option>
                <option value="low">Low / Rainfed / Limited</option>
              </select>
            </label>
          </div>

          <div className="form-two">
            <label>Irrigation source
              <select value={irrigationSource} onChange={(e) => setIrrigationSource(e.target.value)}>
                <option value="Borewell">Borewell</option>
                <option value="Canal">Canal</option>
                <option value="Open well">Open well</option>
                <option value="Rainfed">Rainfed only</option>
                <option value="Drip / Micro-irrigation">Drip / Micro-irrigation</option>
                <option value="Multiple sources">Multiple sources</option>
              </select>
            </label>
            <label>Soil type <small>(optional)</small>
              <select value={soilType} onChange={(e) => setSoilType(e.target.value)}>
                <option value="">Not sure / Read from Soil PDF</option>
                <option value="Red Sandy Loam">Red Sandy Loam</option>
                <option value="Red Loam">Red Loam</option>
                <option value="Black Cotton Soil">Black Clay / Black Cotton</option>
                <option value="Alluvial Soil">Alluvial Soil</option>
                <option value="Lateritic Soil">Lateritic Soil</option>
                <option value="Sandy Loam">Sandy Loam</option>
              </select>
            </label>
          </div>

          <label>Previous crop <small>(optional)</small>
            <input type="text" placeholder="e.g. Paddy, Ragi, Groundnut" value={previousCrop} onChange={(e) => setPreviousCrop(e.target.value)} />
          </label>

          <label>Soil Health Card PDF <small>(optional)</small></label>
          <label className="upload-box">
            <UploadCloud size={22} />
            <span>
              <strong>{soilPdf ? soilPdf.name : "Choose Soil Health Card PDF"}</strong>
              <small>Extracts pH, OC, N, P, K &amp; micronutrients if uploaded</small>
            </span>
            <input type="file" accept=".pdf,application/pdf" onChange={(e) => setSoilPdf(e.target.files?.[0] || null)} />
          </label>

          <label>Land photographs <small>(optional · up to 3 images)</small></label>
          <label className="upload-box">
            <UploadCloud size={22} />
            <span>
              <strong>{landPhotos.length > 0 ? `${landPhotos.length} land photo(s) selected` : "Choose up to 3 land photos"}</strong>
              <small>JPG, PNG or WEBP · surface features only (cannot replace soil lab test)</small>
            </span>
            <input
              type="file"
              accept="image/*"
              multiple
              onChange={(e) => setLandPhotos(Array.from(e.target.files || []).slice(0, 3))}
            />
          </label>
          {landPhotos.length > 0 && (
            <div className="file-list">
              {landPhotos.map((f) => <span key={f.name}><CheckCircle2 size={14} /> {f.name}</span>)}
            </div>
          )}

          {error && (
            <div className="error-banner"><AlertTriangle size={16} /><span>{error}</span></div>
          )}

          <button type="submit" className="btn btn-primary full-btn" disabled={loading}>
            {loading ? <><Loader2 size={16} /> Analysing soil, weather &amp; generating 5 plans...</> : <>Generate 5 Farming Plans <ArrowRight size={16} /></>}
          </button>
        </form>

        <div className="results-stack">
          {!plannerResult && !loading && (
            <section className="panel crop-results">
              <div className="panel-heading">
                <div><div className="eyebrow">READY FOR ANALYSIS</div><h3>Your 5 alternative plans will appear here</h3></div>
              </div>
              <p className="muted-copy">
                Submit your district, land size, and 2–3 crop categories. You can include a Soil Health Card PDF and up to 3 land photos, or proceed without them — AgriWise will clearly note missing soil test values.
              </p>
              <div className="results-foot">
                <ShieldCheck size={16} /> Recommendations are risk-aware options grounded in our 164-crop Karnataka profile library, never guaranteed profit or zero loss.
              </div>
            </section>
          )}

          {soilData && (
            <section className="panel crop-results">
              <div className="panel-heading">
                <div>
                  <div className="eyebrow">AGENT 2 · SOIL &amp; LAND ANALYSIS</div>
                  <h3>Soil &amp; Field Profile</h3>
                </div>
                <span className="soft-tag">
                  {soilData.soil_analysis?.is_simulated
                    ? "Simulated SHC Sample"
                    : soilData.soil_data_provided
                      ? "Extracted from PDF"
                      : "No SHC Uploaded"}
                </span>
              </div>

              <p style={{ fontSize: 12, lineHeight: 1.55, color: "#314436", marginTop: 10 }}>
                {soilData.interpretation?.soil_summary}
              </p>

              {soilData.soil_data_provided && (
                <div className="soil-grid">
                  {[
                    ["ph", "Soil pH"],
                    ["organic_carbon", "Organic Carbon"],
                    ["nitrogen", "Nitrogen (N)"],
                    ["phosphorus", "Phosphorus (P2O5)"],
                    ["potassium", "Potassium (K2O)"],
                    ["zinc", "Zinc (Zn)"],
                  ].map(([key, label]) => {
                    const m = measurements[key];
                    return (
                      <div className="soil-metric" key={key}>
                        <span>{label}</span>
                        <strong>{m?.value !== null && m?.value !== undefined ? `${m.value} ${m.unit || ""}` : "Not found"}</strong>
                        <small>{ratings[key] || "—"}</small>
                      </div>
                    );
                  })}
                </div>
              )}

              {soilData.interpretation?.missing_information?.length > 0 && (
                <div className="warn-banner">
                  <AlertTriangle size={16} />
                  <span>
                    <strong>Missing / unreadable parameters:</strong>{" "}
                    {soilData.interpretation.missing_information.slice(0, 6).join(", ")}
                  </span>
                </div>
              )}

              {soilData.visual_analysis?.status === "analysed" && (
                <div className="plan-reason">
                  <strong>Land photograph observations ({soilData.visual_analysis.number_of_images} photo(s)):</strong>{" "}
                  {soilData.interpretation?.land_visual_summary}
                </div>
              )}
            </section>
          )}

          {fivePlans.length > 0 && (
            <section className="panel crop-results">
              <div className="panel-heading">
                <div>
                  <div className="eyebrow">AGENT 1 · FIVE ALTERNATIVE FARMING PLANS</div>
                  <h3>{fivePlans.length} Diversified Crop Combinations</h3>
                </div>
                <span className="soft-tag">Total land: {plannerResult.farmer_input?.land_area_acres} acres</span>
              </div>

              <div className="plans-grid">
                {fivePlans.map((plan, idx) => (
                  <div className="plan-card" key={idx}>
                    <div className="plan-head">
                      <h4>{plan.plan_name}</h4>
                      <span className={`status-pill ${plan.budget_status === "Within estimated budget" ? "green" : plan.budget_status?.includes("May fit") ? "amber" : "blue"}`}>
                        {plan.budget_status}
                      </span>
                    </div>

                    <div className="plan-meta">
                      <span className="meta-chip">Crops: {plan.number_of_crops}</span>
                      <span className="meta-chip">Allocated: {plan.total_land_acres} ac ({plan.total_allocation_percentage}%)</span>
                      <span className="meta-chip">
                        Est. investment: {plan.estimated_total_cost?.low != null
                          ? `${formatINR(plan.estimated_total_cost.low)} – ${formatINR(plan.estimated_total_cost.high)}`
                          : "Partial cost data"}
                      </span>
                      {plan.crop_duration_range && (
                        <span className="meta-chip">
                          Duration: {plan.crop_duration_range.minimum_days}–{plan.crop_duration_range.maximum_days} days
                        </span>
                      )}
                    </div>

                    <div className="table-scroll">
                      <table className="plan-crops-table">
                        <thead>
                          <tr>
                            <th>CROP</th>
                            <th>CATEGORY</th>
                            <th>AREA</th>
                            <th>SHARE</th>
                            <th>DURATION</th>
                            <th>WATER</th>
                          </tr>
                        </thead>
                        <tbody>
                          {plan.crops.map((c) => (
                            <tr key={c.crop_name}>
                              <td><strong>{c.crop_name}</strong></td>
                              <td>{c.category.replace(/_/g, " ")}</td>
                              <td>{c.allocated_land_acres} ac ({c.allocated_land_guntas} gun.)</td>
                              <td>{c.allocation_percentage}%</td>
                              <td>{c.duration_display}</td>
                              <td>{c.water_requirement}</td>
                            </tr>
                          ))}
                        </tbody>
                      </table>
                    </div>

                    <div className="plan-reason">
                      <strong>Why this combination:</strong> {plan.recommendation_reason}
                      <br />
                      <strong>Expected harvest period:</strong> {plan.expected_harvest_period}
                    </div>

                    <div className="tag-list">
                      {(plan.risks_and_limitations || []).slice(0, 3).map((r, i) => (
                        <span className="mini-tag" key={i}>⚠ {r}</span>
                      ))}
                    </div>

                    <div style={{ fontSize: 9, color: "#7f8d81", marginTop: 6 }}>
                      <strong>Source / verification:</strong> {(plan.verification_status?.data_statuses || []).join(", ")} ·{" "}
                      {(plan.verification_status?.sources || []).slice(0, 2).join("; ")}
                    </div>
                  </div>
                ))}
              </div>

              <div className="results-foot">
                <ShieldCheck size={16} /> {plannerResult.crop_planner?.overall_warning}
              </div>
            </section>
          )}

          {plannerResult?.market_highlights?.length > 0 && (
            <section className="panel crop-results">
              <div className="panel-heading">
                <div><div className="eyebrow">AGENT 4 COORDINATION</div><h3>Market Snapshot for Top Recommended Crops</h3></div>
              </div>
              <div className="plans-grid">
                {plannerResult.market_highlights.map((mh, i) => (
                  <div key={i} className="plan-reason" style={{ margin: 0 }}>
                    <strong>{mh.crop}:</strong>{" "}
                    {mh.best_karnataka_market
                      ? `Observed modal price up to ${formatINR(mh.best_karnataka_market.modal_price)}/qtl at ${mh.best_karnataka_market.market} (${mh.best_karnataka_market.district}) on ${mh.latest_date}.`
                      : mh.message || "No verified mandi record found."}
                  </div>
                ))}
              </div>
            </section>
          )}
        </div>
      </div>
    </div>
  );
}

function CropDoctor({ meta, district, taluk }) {
  const [cropName, setCropName] = useState("Tomato");
  const [customCrop, setCustomCrop] = useState("");
  const [files, setFiles] = useState([]);
  const [symptoms, setSymptoms] = useState("");
  const [cropAge, setCropAge] = useState("");
  const [cropStage, setCropStage] = useState("");
  const [affectedArea, setAffectedArea] = useState("");
  const [spread, setSpread] = useState("");
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");
  const [result, setResult] = useState(null);

  const cropChoices = meta?.all_crops?.length
    ? meta.all_crops
    : ["Tomato", "Ragi", "Rice", "Chilli", "Brinjal", "Cucumber", "Onion", "Coconut", "Arecanut", "Mango", "Banana"];

  const handleSubmit = async (e) => {
    e.preventDefault();
    setError("");
    const activeCrop = cropName === "__other__" ? customCrop.trim() || "Other" : cropName;
    if (!activeCrop) {
      setError("Please select or enter a crop name.");
      return;
    }
    if (files.length === 0) {
      setError("Please upload 1 to 3 clear crop or leaf photographs.");
      return;
    }

    const fd = new FormData();
    fd.append("crop_name", activeCrop);
    for (const file of files.slice(0, 3)) {
      fd.append("images", file);
    }
    if (symptoms.trim()) fd.append("symptoms", symptoms.trim());
    if (cropAge.trim()) fd.append("crop_age", cropAge.trim());
    if (cropStage.trim()) fd.append("crop_stage", cropStage.trim());
    if (affectedArea.trim()) fd.append("affected_area", affectedArea.trim());
    if (spread.trim()) fd.append("spread", spread.trim());
    if (district) fd.append("district", district);
    if (taluk) fd.append("taluk", taluk);

    setLoading(true);
    try {
      const resp = await fetch(`${API_BASE}/api/crop-doctor`, { method: "POST", body: fd });
      const data = await resp.json();
      if (!resp.ok) {
        throw new Error(data.detail || "Disease analysis failed.");
      }
      setResult(data);
    } catch (err) {
      setError(err.message || "Could not connect to Crop Doctor service.");
    } finally {
      setLoading(false);
    }
  };

  const report = result?.farmer_report;
  const probableList = report?.probable_diseases || [];
  const chem = report?.chemical_management;

  return (
    <div className="page-content">
      <div className="module-intro">
        <div className="module-icon orange-module"><Stethoscope size={23} /></div>
        <div>
          <div className="eyebrow">AGENT 3 · CROP DISEASE DOCTOR</div>
          <h2>Preliminary disease triage &amp; safe management.</h2>
          <p>Upload 1–3 crop or leaf photos. Gemini Flash Vision (with local Qwen-VL fallback) inspects visible signs without inventing pesticide doses.</p>
        </div>
      </div>

      <div className="doctor-layout">
        <form className="panel form-panel" onSubmit={handleSubmit}>
          <div className="panel-heading">
            <div><h3>Crop health submission</h3><p>Photos required (1–3). Other details are optional.</p></div>
            <span className="soft-tag">Vision AI</span>
          </div>

          <label>Crop name <span>*</span>
            <select value={cropName} onChange={(e) => setCropName(e.target.value)}>
              {cropChoices.map((c) => <option key={c} value={c}>{c}</option>)}
              <option value="__other__">Other (type crop name)</option>
            </select>
          </label>
          {cropName === "__other__" && (
            <input
              style={{ marginTop: 8 }}
              type="text"
              placeholder="Enter crop name"
              value={customCrop}
              onChange={(e) => setCustomCrop(e.target.value)}
            />
          )}

          <label>Upload crop/leaf photos <span>*</span> (1–3 images)</label>
          <label className="photo-upload">
            <UploadCloud size={27} />
            <strong>{files.length > 0 ? `${files.length} photo(s) ready` : "Click to upload photos"}</strong>
            <small>JPG, PNG or WEBP · up to 3 images</small>
            <input
              type="file"
              accept="image/*"
              multiple
              onChange={(e) => setFiles(Array.from(e.target.files || []).slice(0, 3))}
            />
          </label>
          {files.length > 0 && (
            <div className="file-list">
              {files.map((f) => <span key={f.name}><CheckCircle2 size={14} /> {f.name}</span>)}
            </div>
          )}

          <label>Symptoms observed <small>(optional)</small>
            <textarea
              rows="3"
              placeholder="e.g. brown concentric spots on older leaves, yellowing, curling..."
              value={symptoms}
              onChange={(e) => setSymptoms(e.target.value)}
            />
          </label>

          <div className="form-two">
            <label>Crop age <small>(optional)</small>
              <input type="text" placeholder="e.g. 45 days" value={cropAge} onChange={(e) => setCropAge(e.target.value)} />
            </label>
            <label>Growth stage <small>(optional)</small>
              <input type="text" placeholder="e.g. Flowering / Fruiting" value={cropStage} onChange={(e) => setCropStage(e.target.value)} />
            </label>
          </div>

          <div className="form-two">
            <label>Affected area <small>(optional)</small>
              <input type="text" placeholder="e.g. ~10% of plants" value={affectedArea} onChange={(e) => setAffectedArea(e.target.value)} />
            </label>
            <label>Is it spreading? <small>(optional)</small>
              <select value={spread} onChange={(e) => setSpread(e.target.value)}>
                <option value="">Not sure</option>
                <option value="Yes, spreading rapidly">Yes, spreading rapidly</option>
                <option value="Slowly spreading">Slowly spreading</option>
                <option value="Limited to a few plants">Limited to a few plants</option>
              </select>
            </label>
          </div>

          {error && <div className="error-banner"><AlertTriangle size={16} /><span>{error}</span></div>}

          <button type="submit" className="btn btn-primary full-btn" disabled={loading}>
            {loading ? <><Loader2 size={16} /> Analysing photographs...</> : <>Analyze Crop Health <ArrowRight size={16} /></>}
          </button>
        </form>

        <div className="results-stack">
          {!result && !loading && (
            <section className="panel guidance-panel">
              <div className="guidance-art">
                <div className="leaf-circle"><Leaf size={48} /></div>
                <div className="spark spark-a" /><div className="spark spark-b" />
              </div>
              <div className="eyebrow">BEFORE YOU UPLOAD</div>
              <h3>Help us see the signs clearly.</h3>
              <ul>
                <li><CheckCircle2 /> Take photos in natural daylight.</li>
                <li><CheckCircle2 /> Capture both affected and healthy leaves.</li>
                <li><CheckCircle2 /> Keep the whole leaf in sharp focus.</li>
                <li><CheckCircle2 /> Include the leaf underside if possible.</li>
              </ul>
              <div className="safety-note">
                <ShieldCheck size={17} />
                <p>
                  Image-based predictions are preliminary possibilities, not a confirmed laboratory diagnosis.
                  AgriWise never invents pesticide dosages; chemical options appear only when verified in our crop-specific registry.
                </p>
              </div>
            </section>
          )}

          {result && report && (
            <section className="panel guidance-panel">
              <div className="panel-heading">
                <div>
                  <div className="eyebrow">PRELIMINARY IMAGE ASSESSMENT · {result.model_used}</div>
                  <h3>{report.crop} — Severity: {report.severity}</h3>
                </div>
                <span className="soft-tag">Image quality: {report.image_quality}</span>
              </div>

              {report.image_quality === "poor" && (
                <div className="warn-banner">
                  <AlertTriangle size={16} />
                  <span>The uploaded image appears unclear. Please retake in daylight for a better assessment.</span>
                </div>
              )}

              {report.visible_symptoms?.length > 0 && (
                <div className="tag-list" style={{ marginTop: 10 }}>
                  {report.visible_symptoms.map((s, i) => <span className="mini-tag" key={i}>{s}</span>)}
                </div>
              )}

              <h4 style={{ margin: "14px 0 6px", fontSize: 13 }}>Probable Disease Possibilities (1–3)</h4>
              {probableList.length > 0 ? probableList.map((m, i) => (
                <div className="disease-card" key={i}>
                  <div className="disease-card-head">
                    <strong>{i + 1}. {m.disease_name} ({m.cause_type})</strong>
                    <span className="status-pill amber">Model score: {m.confidence}%</span>
                  </div>
                  <p style={{ fontSize: 11, lineHeight: 1.5, color: "#3d4e40", margin: "8px 0 4px" }}>{m.explanation}</p>
                  <p style={{ fontSize: 10, color: "#5d6d60", margin: 0 }}>
                    <strong>Next action:</strong> {m.recommended_next_action}
                  </p>
                </div>
              )) : (
                <div className="plan-reason">{report.probable_disease}</div>
              )}

              <h4 style={{ margin: "16px 0 6px", fontSize: 13 }}>Natural &amp; Cultural Management</h4>
              <ul style={{ marginTop: 6 }}>
                {(report.natural_management || []).map((item, idx) => (
                  <li key={idx}><CheckCircle2 /> <span>{item}</span></li>
                ))}
              </ul>

              <h4 style={{ margin: "16px 0 6px", fontSize: 13 }}>Chemical Management (Label-Verified Only)</h4>
              {chem?.products?.length > 0 ? chem.products.map((prod, idx) => (
                <div className="disease-card" key={idx}>
                  <strong>{prod.product_name} ({prod.active_ingredient})</strong>
                  <p style={{ fontSize: 10, margin: "4px 0" }}>
                    Dose: {prod.dose} {prod.dose_unit} · Method: {prod.application_method} · PHI: {prod.waiting_period || prod.pre_harvest_interval || "See label"}
                  </p>
                  <p style={{ fontSize: 9, color: "#6e7d71", margin: 0 }}>Source: {prod.source || prod.source_name}</p>
                </div>
              )) : (
                <div className="warn-banner">
                  <AlertTriangle size={16} />
                  <span>{chem?.message || report.medicine_suggestion}</span>
                </div>
              )}

              {result.weather_spraying_advisory?.length > 0 && (
                <div className="advisory-list">
                  {result.weather_spraying_advisory.map((adv, idx) => (
                    <div key={idx} className={`advisory-item ${adv.level}`}>
                      <strong>Weather Check · {adv.topic}</strong>
                      <span>{adv.message}</span>
                    </div>
                  ))}
                </div>
              )}

              <div className="safety-note">
                <ShieldCheck size={17} />
                <p>{result.important_warning}</p>
              </div>
            </section>
          )}
        </div>
      </div>
    </div>
  );
}

function MarketIntelligence({ district, setDistrict, districts, marketSummary, onRefreshSummary }) {
  const [commodity, setCommodity] = useState("Tomato");
  const [refreshApi, setRefreshApi] = useState(false);
  const [allowDemo, setAllowDemo] = useState(false);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");
  const [agentResult, setAgentResult] = useState(null);
  const [tableFilter, setTableFilter] = useState("");

  const availableCommodities = useMemo(() => {
    const set = new Set(["Tomato", "Onion", "Ragi", "Maize", "Potato", "Groundnut", "Green Chilli"]);
    for (const r of marketSummary?.records || []) {
      if (r.commodity) set.add(r.commodity);
    }
    return Array.from(set).sort();
  }, [marketSummary]);

  const runAnalysis = async (opts = {}) => {
    const useRefresh = opts.refresh !== undefined ? opts.refresh : refreshApi;
    setError("");
    setLoading(true);
    try {
      const resp = await fetch(`${API_BASE}/market/agent`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          commodity: commodity.trim(),
          farmer_district: district,
          refresh_api: useRefresh,
          allow_demo_fallback: allowDemo,
        }),
      });
      const data = await resp.json();
      if (!resp.ok) {
        throw new Error(data.detail || "Market intelligence request failed.");
      }
      setAgentResult(data);
    } catch (err) {
      setError(err.message || "Could not connect to Market Intelligence backend.");
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    runAnalysis({ refresh: false });
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, []);

  const displayRows = useMemo(() => {
    const rows = agentResult?.current_observations || marketSummary?.records || [];
    if (!tableFilter.trim()) return rows.slice(0, 40);
    const q = tableFilter.toLowerCase();
    return rows.filter(
      (r) =>
        (r.commodity || "").toLowerCase().includes(q) ||
        (r.market || "").toLowerCase().includes(q) ||
        (r.district || "").toLowerCase().includes(q)
    ).slice(0, 40);
  }, [agentResult, marketSummary, tableFilter]);

  const snap = agentResult?.market_snapshot;
  const trend = agentResult?.historical_price_trend;
  const schemes = agentResult?.government_schemes?.schemes || [];

  return (
    <div className="page-content">
      <div className="module-intro">
        <div className="module-icon purple-module"><BarChart3 size={23} /></div>
        <div>
          <div className="eyebrow">AGENT 4 · MARKET INTELLIGENCE &amp; GOVERNMENT SCHEMES</div>
          <h2>Real mandi records, risk checks &amp; schemes.</h2>
          <p>Separates live AGMARKNET API observations, verified historical SQL/CSV records, and clearly labelled demo fallbacks.</p>
        </div>
      </div>

      <section className="panel" style={{ marginBottom: 16 }}>
        <div className="inline-controls">
          <div style={{ flex: "1 1 200px" }}>
            <div className="eyebrow" style={{ marginBottom: 4 }}>COMMODITY</div>
            <input
              list="commodity-list"
              className="top-select"
              style={{ maxWidth: "100%", width: "100%", padding: "10px 12px" }}
              value={commodity}
              onChange={(e) => setCommodity(e.target.value)}
              placeholder="e.g. Tomato, Onion, Ragi..."
            />
            <datalist id="commodity-list">
              {availableCommodities.map((c) => <option key={c} value={c} />)}
            </datalist>
          </div>

          <div style={{ flex: "1 1 180px" }}>
            <div className="eyebrow" style={{ marginBottom: 4 }}>FARMER DISTRICT</div>
            <select
              className="top-select"
              style={{ maxWidth: "100%", width: "100%", padding: "10px 12px" }}
              value={district}
              onChange={(e) => setDistrict(e.target.value)}
            >
              {Object.keys(districts).map((d) => <option key={d} value={d}>{d}</option>)}
            </select>
          </div>

          <label style={{ display: "flex", alignItems: "center", gap: 6, fontSize: 11, color: "#4d5c50", marginTop: 14 }}>
            <input type="checkbox" checked={refreshApi} onChange={(e) => setRefreshApi(e.target.checked)} />
            Try live data.gov.in API
          </label>

          <label style={{ display: "flex", alignItems: "center", gap: 6, fontSize: 11, color: "#4d5c50", marginTop: 14 }}>
            <input type="checkbox" checked={allowDemo} onChange={(e) => setAllowDemo(e.target.checked)} />
            Allow simulated fallback if missing
          </label>

          <button type="button" className="btn btn-primary" style={{ marginTop: 14 }} onClick={() => runAnalysis()} disabled={loading}>
            {loading ? <><Loader2 size={15} /> Analysing...</> : <>Analyze Market <ArrowRight size={15} /></>}
          </button>
          <button type="button" className="btn btn-secondary" style={{ marginTop: 14 }} onClick={() => onRefreshSummary(true)}>
            <RefreshCw size={14} /> Refresh Summary
          </button>
        </div>

        {error && <div className="error-banner"><AlertTriangle size={16} /><span>{error}</span></div>}
      </section>

      {agentResult?.is_simulated && (
        <div className="sim-banner">
          SIMULATED DEMO DATA — NOT LIVE MARKET PRICES. Synthetic demonstration values shown only because no verified record matched.
        </div>
      )}

      {agentResult && (
        <div className="market-alert">
          <div><Activity size={18} /></div>
          <p>
            <strong>Data Category &amp; Freshness:</strong>{" "}
            {agentResult.data_category_label || agentResult.data_category} ·{" "}
            API status: <code>{agentResult.api_status}</code> ·{" "}
            {agentResult.data_date_range
              ? `Observation date(s): ${agentResult.data_date_range.from} to ${agentResult.data_date_range.to}`
              : agentResult.message}
          </p>
        </div>
      )}

      {agentResult?.status === "unavailable" && (
        <div className="warn-banner">
          <AlertTriangle size={16} />
          <span>{agentResult.message}</span>
        </div>
      )}

      {snap && (
        <div className="stats-grid" style={{ marginBottom: 16 }}>
          <StatCard
            label={`Best in ${district}`}
            value={snap.best_local_market ? formatINR(snap.best_local_market.modal_price) : "No local row"}
            detail={snap.best_local_market ? `${snap.best_local_market.market} · ${snap.best_local_market.arrival_date}` : "Compare nearby districts"}
            icon={MapPin}
            color="mint"
          />
          <StatCard
            label="Highest Karnataka modal"
            value={snap.best_state_market ? formatINR(snap.best_state_market.modal_price) : "N/A"}
            detail={snap.best_state_market ? `${snap.best_state_market.market} (${snap.best_state_market.district})` : ""}
            icon={TrendingUp}
            color="lavender"
            trend="up"
          />
          <StatCard
            label="Modal price spread"
            value={`${formatINR(snap.min_modal_price)} – ${formatINR(snap.max_modal_price)}`}
            detail={`Median ${formatINR(snap.median_modal_price)} across ${snap.markets_with_observations} markets`}
            icon={BarChart3}
            color="peach"
          />
          <StatCard
            label="Latest observation date"
            value={snap.latest_observation_date || "N/A"}
            detail={snap.price_unit}
            icon={CalendarDays}
            color="sky"
          />
        </div>
      )}

      {agentResult?.status === "success" && (
        <div className="dashboard-grid" style={{ marginBottom: 16 }}>
          <section className="panel">
            <div className="panel-heading">
              <div><div className="eyebrow">PRICE TREND &amp; OVERSUPPLY CHECK</div><h3>Historical Trend Analysis</h3></div>
              <span className="soft-tag">{trend?.trend_direction || "Checked"}</span>
            </div>
            <p className="muted-copy" style={{ fontSize: 11, color: "#3d4e40" }}>{trend?.note}</p>
            {trend?.series?.length > 1 && (
              <div style={{ height: 150, marginTop: 10 }}>
                <ResponsiveContainer width="100%" height="100%">
                  <AreaChart data={trend.series} margin={{ top: 8, right: 8, left: -12, bottom: 0 }}>
                    <CartesianGrid stroke="#edf1eb" vertical={false} />
                    <XAxis dataKey="date" tick={{ fill: "#839186", fontSize: 10 }} />
                    <YAxis tick={{ fill: "#839186", fontSize: 10 }} />
                    <Tooltip formatter={(v) => [`₹${v}/qtl`, "Avg modal price"]} />
                    <Area type="monotone" dataKey="avg_modal_price" stroke="#347b53" strokeWidth={2} fill="#e8f3eb" />
                  </AreaChart>
                </ResponsiveContainer>
              </div>
            )}
            <div className="tag-list" style={{ marginTop: 10 }}>
              {(agentResult.price_risks || []).map((risk, idx) => (
                <div className="warn-banner" style={{ margin: 0, width: "100%" }} key={idx}>
                  <AlertTriangle size={15} /><span>{risk}</span>
                </div>
              ))}
            </div>
          </section>

          <section className="panel">
            <div className="panel-heading">
              <div><div className="eyebrow">MARKETING STRATEGY</div><h3>Practical Selling Options</h3></div>
            </div>
            <ul style={{ listStyle: "none", padding: 0, margin: "12px 0 0", display: "grid", gap: 10 }}>
              {(agentResult.marketing_strategy || []).map((tip, i) => (
                <li key={i} style={{ display: "flex", gap: 8, fontSize: 11, lineHeight: 1.5, color: "#3b4c3f" }}>
                  <CheckCircle2 size={15} style={{ flex: "none", color: "#388457", marginTop: 2 }} />
                  <span>{tip}</span>
                </li>
              ))}
            </ul>
          </section>
        </div>
      )}

      <section className="panel market-panel">
        <div className="panel-heading market-head">
          <div>
            <div className="eyebrow">KARNATAKA APMC OBSERVATIONS</div>
            <h3>Market-wise observed prices</h3>
            <p>Dates and sources come directly from SQL / project CSV / AGMARKNET records.</p>
          </div>
          <span className="soft-tag">{displayRows.length} rows shown</span>
        </div>
        <div className="table-tools">
          <div className="search-field">
            <Search size={16} />
            <input placeholder="Filter by crop, market or district..." value={tableFilter} onChange={(e) => setTableFilter(e.target.value)} />
          </div>
        </div>
        <div className="table-scroll">
          <table>
            <thead>
              <tr>
                <th>COMMODITY</th><th>MARKET</th><th>DISTRICT</th><th>VARIETY / GRADE</th>
                <th>MIN–MAX (₹)</th><th>MODAL (₹)</th><th>ARRIVAL DATE</th><th>SOURCE</th>
              </tr>
            </thead>
            <tbody>
              {displayRows.map((r, i) => (
                <tr key={i}>
                  <td><strong>{r.commodity}</strong></td>
                  <td>{r.market}</td>
                  <td>{r.district}</td>
                  <td>{[r.variety, r.grade].filter(Boolean).join(" · ") || "—"}</td>
                  <td>{formatINR(r.min_price)} – {formatINR(r.max_price)}</td>
                  <td className="price-cell">{formatINR(r.modal_price)}</td>
                  <td>{r.arrival_date}</td>
                  <td>{r.source}</td>
                </tr>
              ))}
            </tbody>
          </table>
          {displayRows.length === 0 && <div className="empty-state">No matching APMC records found.</div>}
        </div>
        <div className="table-foot">{agentResult?.data_disclaimer || marketSummary?.disclaimer}</div>
      </section>

      {schemes.length > 0 && (
        <section className="panel" style={{ marginTop: 16 }}>
          <div className="panel-heading">
            <div>
              <div className="eyebrow">KARNATAKA &amp; INDIAN AGRICULTURAL SCHEMES</div>
              <h3>Relevant Government Support Schemes</h3>
              <p>{agentResult?.government_schemes?.eligibility_disclaimer}</p>
            </div>
          </div>
          <div className="schemes-grid">
            {schemes.map((s) => (
              <div className="scheme-card" key={s.scheme_name}>
                <h4>{s.scheme_name}</h4>
                <p><strong>Purpose:</strong> {s.purpose}</p>
                <p><strong>Eligibility:</strong> {s.eligibility_conditions}</p>
                <p><strong>Benefit:</strong> {s.potential_benefit}</p>
                <p><strong>How to apply:</strong> {s.application_method}</p>
                <p style={{ fontSize: 9, color: "#808e82" }}>Source: {s.source} · Verified: {s.last_verified_date}</p>
                <a href={s.official_link} target="_blank" rel="noreferrer">
                  Official portal <ExternalLink size={12} />
                </a>
              </div>
            ))}
          </div>
        </section>
      )}
    </div>
  );
}

export default function App() {
  const [page, setPage] = useState("dashboard");
  const [mobileOpen, setMobileOpen] = useState(false);
  const [meta, setMeta] = useState(null);
  const [district, setDistrict] = useState("Mandya");
  const [taluk, setTaluk] = useState("Maddur");
  const [apiStatus, setApiStatus] = useState({ ok: false, loading: true });
  const [weather, setWeather] = useState(null);
  const [weatherLoading, setWeatherLoading] = useState(false);
  const [weatherError, setWeatherError] = useState("");
  const [gpsStatus, setGpsStatus] = useState("");
  const [marketSummary, setMarketSummary] = useState(null);
  const [plannerResult, setPlannerResult] = useState(null);

  const districts = meta?.districts || FALLBACK_DISTRICTS;

  const checkHealth = async () => {
    setApiStatus((prev) => ({ ...prev, loading: true }));
    try {
      const resp = await fetch(`${API_BASE}/health`);
      setApiStatus({ ok: resp.ok, loading: false });
    } catch {
      setApiStatus({ ok: false, loading: false });
    }
  };

  const fetchWeather = async ({ district: d, taluk: t, lat, lon } = {}) => {
    setWeatherLoading(true);
    setWeatherError("");
    try {
      const params = new URLSearchParams();
      if (lat !== undefined && lon !== undefined) {
        params.set("lat", String(lat));
        params.set("lon", String(lon));
      } else {
        if (d) params.set("district", d);
        if (t) params.set("taluk", t);
      }
      const resp = await fetch(`${API_BASE}/api/weather?${params.toString()}`);
      const data = await resp.json();
      if (!resp.ok || !data.success) {
        setWeatherError(data.message || "Weather service unavailable.");
      } else {
        setWeather(data);
      }
    } catch {
      setWeatherError("Could not reach weather endpoint. Verify backend server is running.");
    } finally {
      setWeatherLoading(false);
    }
  };

  const fetchMarketSummary = async (refresh = false) => {
    try {
      const resp = await fetch(`${API_BASE}/market/summary?refresh=${refresh ? "true" : "false"}`);
      if (resp.ok) {
        setMarketSummary(await resp.json());
      }
    } catch {
      // Handled by UI unavailable state
    }
  };

  const handleUseGps = () => {
    if (!navigator.geolocation) {
      setWeatherError("Browser GPS is not supported on this device.");
      return;
    }
    setGpsStatus("Requesting GPS permission...");
    navigator.geolocation.getCurrentPosition(
      (pos) => {
        const { latitude, longitude } = pos.coords;
        setGpsStatus(`GPS: ${latitude.toFixed(4)}, ${longitude.toFixed(4)}`);
        fetchWeather({ lat: latitude, lon: longitude });
      },
      (err) => {
        setGpsStatus("");
        setWeatherError(`GPS permission denied or unavailable (${err.message}). Using selected district instead.`);
      },
      { timeout: 10000 }
    );
  };

  useEffect(() => {
    checkHealth();
    fetch(`${API_BASE}/api/meta/locations`)
      .then((r) => (r.ok ? r.json() : null))
      .then((data) => { if (data?.success) setMeta(data); })
      .catch(() => {});
    fetchMarketSummary(false);
    fetchWeather({ district: "Mandya", taluk: "Maddur" });
  }, []);

  const titles = {
    dashboard: ["Overview & Weather", "Real-time weather, market snapshot and Karnataka farm intelligence."],
    planner: ["Crop Planner (Agents 1 & 2)", "Soil report extraction, land visual analysis and 5 diversified crop plans."],
    doctor: ["Crop Doctor (Agent 3)", "Leaf image disease assessment with natural & label-verified guidance."],
    market: ["Market Intelligence (Agent 4)", "AGMARKNET records, risk analysis, selling strategy and schemes."],
  };
  const [title, subtitle] = titles[page];

  return (
    <div className="app-shell">
      <Sidebar page={page} setPage={setPage} mobileOpen={mobileOpen} setMobileOpen={setMobileOpen} apiStatus={apiStatus} />
      <main className="main-area">
        <Header
          title={title}
          subtitle={subtitle}
          setMobileOpen={setMobileOpen}
          district={district}
          setDistrict={(d) => {
            setDistrict(d);
            const t = (districts[d] || [])[0] || "";
            setTaluk(t);
            fetchWeather({ district: d, taluk: t });
          }}
          districts={districts}
          apiStatus={apiStatus}
          onRefreshHealth={checkHealth}
        />
        {page === "dashboard" && (
          <Dashboard
            setPage={setPage}
            district={district}
            setDistrict={setDistrict}
            taluk={taluk}
            setTaluk={setTaluk}
            districts={districts}
            weather={weather}
            weatherLoading={weatherLoading}
            weatherError={weatherError}
            onFetchWeather={fetchWeather}
            onUseGps={handleUseGps}
            gpsStatus={gpsStatus}
            marketSummary={marketSummary}
            plannerResult={plannerResult}
            meta={meta}
          />
        )}
        {page === "planner" && (
          <CropPlanner
            district={district}
            setDistrict={setDistrict}
            taluk={taluk}
            setTaluk={setTaluk}
            districts={districts}
            plannerResult={plannerResult}
            setPlannerResult={setPlannerResult}
          />
        )}
        {page === "doctor" && <CropDoctor meta={meta} district={district} taluk={taluk} />}
        {page === "market" && (
          <MarketIntelligence
            district={district}
            setDistrict={setDistrict}
            districts={districts}
            marketSummary={marketSummary}
            onRefreshSummary={fetchMarketSummary}
          />
        )}
        <footer className="footer">
          <span>© {CURRENT_YEAR} Abhivridhi Agri · AgriWise</span>
          <span>Karnataka-first AI Agricultural Decision Support <Leaf size={13} /></span>
        </footer>
      </main>
    </div>
  );
}
