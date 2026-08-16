"use client";
import { FormEvent, useEffect, useMemo, useState } from "react";
type Measurement = {
    id: string;
    date: string;
    weight: number;
    waist?: number;
    hip?: number;
    chest?: number;
    thigh?: number;
    fat?: number;
    muscle?: number;
    lean?: number;
    visceral?: number;
    water?: number;
    note?: string;
};
type Meal = {
    id: string;
    date: string;
    time: string;
    title: string;
    description: string;
    amount: string;
    reason: string;
    hunger?: string;
    satiety?: string;
    meds?: string;
    supplements?: string;
};
type Checkin = {
    id: string;
    date: string;
    sleep?: string;
    stress?: string;
    activity?: string;
    symptoms?: string;
    notes?: string;
};
type Store = {
    measurements: Measurement[];
    meals: Meal[];
    checkins: Checkin[];
};
type Modal = "meal" | "measure" | "medication" | "checkin" | null;
const localToday = () => {
    const now = new Date();
    return new Date(now.getTime() - now.getTimezoneOffset() * 60000).toISOString().slice(0, 10);
};
const TODAY = localToday();
const STORAGE_KEY = "viva-health-diary-v1";
const NAV = ["Hoje", "Histórico", "Evolução", "Relatório"];
const REASONS = ["Fome", "Medicação", "Quebra de energia/concentração", "Hábito", "Prazer", "Ansiedade/stress", "Refeição planeada"];
const LEVELS = ["Nenhuma", "Pouca", "Média", "Muita"];
const initialData: Store = { measurements: [], meals: [], checkins: [] };
const id = () => `${Date.now()}-${Math.random().toString(16).slice(2)}`;
const numberValue = (value: FormDataEntryValue | null) => value ? Number(String(value).replace(",", ".")) : undefined;
const formatDate = (date: string, short = false) => new Intl.DateTimeFormat("pt-PT", short
    ? { day: "2-digit", month: "short" }
    : { day: "numeric", month: "long", year: "numeric" }).format(new Date(`${date}T12:00:00`));
export default function HealthApp() {
    const [view, setView] = useState("Hoje");
    const [modal, setModal] = useState<Modal>(null);
    const [data, setData] = useState<Store>(initialData);
    const [period, setPeriod] = useState("30");
    const [loaded, setLoaded] = useState(false);
    const [toast, setToast] = useState("");
    useEffect(() => {
        try {
            const saved = localStorage.getItem(STORAGE_KEY);
            if (saved)
                setData(JSON.parse(saved));
        }
        catch { /* Local storage may be unavailable in private browsing. */ }
        setLoaded(true);
    }, []);
    useEffect(() => {
        if (loaded)
            localStorage.setItem(STORAGE_KEY, JSON.stringify(data));
    }, [data, loaded]);
    useEffect(() => {
        if (!toast)
            return;
        const timer = setTimeout(() => setToast(""), 2400);
        return () => clearTimeout(timer);
    }, [toast]);
    const latest = [...data.measurements].sort((a, b) => b.date.localeCompare(a.date))[0];
    const dates = [...new Set([
            ...data.measurements.map((item) => item.date),
            ...data.meals.map((item) => item.date),
            ...data.checkins.map((item) => item.date),
        ])].sort().reverse();
    const filteredMeasurements = useMemo(() => {
        const cutoff = new Date(`${TODAY}T12:00:00`);
        cutoff.setDate(cutoff.getDate() - Number(period));
        return data.measurements.filter((item) => new Date(`${item.date}T12:00:00`) >= cutoff);
    }, [data.measurements, period]);
    const saveEntry = (event: FormEvent<HTMLFormElement>) => {
        event.preventDefault();
        const form = new FormData(event.currentTarget);
        const date = String(form.get("date") || TODAY);
        if (modal === "meal") {
            const meal: Meal = {
                id: id(), date, time: String(form.get("time") || ""),
                title: String(form.get("title") || "Refeição"),
                description: String(form.get("description") || ""),
                amount: String(form.get("amount") || ""), reason: String(form.get("reason") || ""),
                hunger: String(form.get("hunger") || ""), satiety: String(form.get("satiety") || ""),
            };
            setData((current) => ({ ...current, meals: [...current.meals, meal] }));
        }
        if (modal === "measure") {
            const measurement: Measurement = {
                id: id(), date, weight: numberValue(form.get("weight")) || 0,
                waist: numberValue(form.get("waist")), hip: numberValue(form.get("hip")),
                chest: numberValue(form.get("chest")), thigh: numberValue(form.get("thigh")),
                fat: numberValue(form.get("fat")), muscle: numberValue(form.get("muscle")),
                lean: numberValue(form.get("lean")), visceral: numberValue(form.get("visceral")),
                water: numberValue(form.get("water")), note: String(form.get("note") || ""),
            };
            setData((current) => ({ ...current, measurements: [...current.measurements, measurement] }));
        }
        if (modal === "medication") {
            const medication: Meal = {
                id: id(), date, time: String(form.get("time") || ""), title: "Medicação e suplementos",
                description: "Registo isolado de toma.", amount: "", reason: "Medicação",
                meds: String(form.get("meds") || ""), supplements: String(form.get("supplements") || ""),
            };
            setData((current) => ({ ...current, meals: [...current.meals, medication] }));
        }
        if (modal === "checkin") {
            const checkin: Checkin = {
                id: id(), date, sleep: String(form.get("sleep") || ""), stress: String(form.get("stress") || ""),
                activity: String(form.get("activity") || ""), symptoms: String(form.get("symptoms") || ""),
                notes: String(form.get("notes") || ""),
            };
            setData((current) => ({ ...current, checkins: [...current.checkins, checkin] }));
        }
        setModal(null);
        setToast("Registo guardado neste dispositivo");
    };
    return <main className="app-shell">
    <aside className="sidebar">
      <div className="brand"><span>V</span><div><strong>Viva</strong><small>Diário de saúde</small></div></div>
      <nav aria-label="Navegação principal">{NAV.map((item) => <button key={item} className={view === item ? "active" : ""} onClick={() => setView(item)}>{item}</button>)}</nav>
      <div className="privacy"><strong>Os teus dados são teus</strong><span>Guardados apenas neste dispositivo.</span></div>
    </aside>
    <section className="workspace">
      {view === "Hoje" && <Today data={data} latest={latest} open={setModal} go={setView}/>}
      {view === "Histórico" && <History data={data} dates={dates} open={setModal}/>}
      {view === "Evolução" && <Evolution data={data} rows={filteredMeasurements} period={period} setPeriod={setPeriod}/>}
      {view === "Relatório" && <Report data={data} rows={filteredMeasurements} period={period} setPeriod={setPeriod}/>}
    </section>
    {modal && <EntryModal kind={modal} close={() => setModal(null)} save={saveEntry}/>}
    {toast && <div className="toast">✓ {toast}</div>}
  </main>;
}
function Today({ data, latest, open, go }: {
    data: Store;
    latest?: Measurement;
    open: (value: Modal) => void;
    go: (value: string) => void;
}) {
    const actions: Array<[
        string,
        string,
        Exclude<Modal, null>
    ]> = [
        ["+", "Refeição", "meal"], ["↗", "Peso e medidas", "measure"],
        ["✓", "Medicação", "medication"], ["☾", "Como estou", "checkin"],
    ];
    const meals = data.meals.filter((item) => item.date === TODAY);
    const checks = data.checkins.filter((item) => item.date === TODAY);
    return <>
    <header className="topbar"><div><p>{new Intl.DateTimeFormat("pt-PT", { weekday: "long", day: "numeric", month: "long" }).format(new Date(`${TODAY}T12:00:00`)).toUpperCase()}</p><h1>O teu diário de saúde.</h1><span>Regista só o que conseguires. O contexto também conta.</span></div><button className="report-button" onClick={() => go("Relatório")}>Gerar relatório para consulta</button></header>
    <section className="quick-section"><div className="section-heading"><div><p>REGISTO RÁPIDO</p><h2>O que queres registar?</h2></div><span>Leva menos de um minuto</span></div><div className="quick-grid">{actions.map(([icon, label, target], index) => <button className={`quick-card quick-${index}`} key={label} onClick={() => open(target)}><b>{icon}</b><span>{label}</span></button>)}</div></section>
    {latest ? <section className="snapshot"><div className="section-heading"><div><p>ÚLTIMA MEDIÇÃO · {formatDate(latest.date, true).toUpperCase()}</p><h2>O teu ponto de partida</h2></div><button className="text-button" onClick={() => go("Evolução")}>Ver evolução →</button></div><div className="metrics-grid"><Metric name="Peso" value={latest.weight} unit="kg" dark/><Metric name="Cintura" value={latest.waist} unit="cm"/><Metric name="Gordura corporal" value={latest.fat} unit="%"/><Metric name="Massa muscular" value={latest.muscle} unit="kg"/></div></section> : <section className="welcome-card"><div><p>COMEÇA AQUI</p><h2>Cria o teu ponto de partida</h2><span>Podes começar apenas pelo peso. As restantes medidas são opcionais.</span></div><button className="report-button" onClick={() => open("measure")}>Registar primeira medição</button></section>}
    <section className="today-card"><div className="day-title"><div className="date-box"><b>{new Date(`${TODAY}T12:00:00`).getDate()}</b><span>{new Intl.DateTimeFormat("pt-PT", { month: "short" }).format(new Date(`${TODAY}T12:00:00`)).replace(".", "").toUpperCase()}</span></div><div><p>HOJE</p><h2>{meals.length + checks.length} registo(s) até agora</h2></div><button onClick={() => open("meal")}>+ Adicionar</button></div>{meals.map((meal) => <MealRow key={meal.id} meal={meal}/>)}{checks.map((item) => <CheckRow key={item.id} item={item}/>)}{meals.length + checks.length === 0 && <div className="empty-day"><strong>O dia está em branco.</strong><span>Usa os botões acima quando quiseres registar alguma coisa.</span></div>}</section>
  </>;
}
function Metric({ name, value, unit, dark }: {
    name: string;
    value?: number;
    unit: string;
    dark?: boolean;
}) {
    return <article className={`metric ${dark ? "primary" : ""}`}><span>{name}</span><strong>{value?.toLocaleString("pt-PT") ?? "—"} <small>{unit}</small></strong><em>{dark ? "Registado no diário" : name === "Cintura" ? "Ao nível do umbigo" : "Valor estimado"}</em></article>;
}
function MealRow({ meal }: {
    meal: Meal;
}) {
    return <article className="timeline-item"><span className="time">{meal.time || "MANHÃ"}</span><div className="timeline-dot">●</div><div className="meal"><div><span>{meal.title.toUpperCase()}</span><em>{meal.hunger ? `${meal.hunger} fome · ` : ""}{meal.reason}</em></div><h3>{meal.title === "Pequeno-almoço" ? "Pão de cereais com manteiga e cevada" : meal.title}</h3><p>{meal.description}{meal.amount ? ` Quantidade aproximada: ${meal.amount}.` : ""}</p><div className="tags">{meal.meds?.split(";").map((item) => <span key={item}>{item.trim()}</span>)}{meal.supplements && <span>{meal.supplements.split(";").length} suplementos</span>}{meal.satiety && <span>Saciedade: {meal.satiety}</span>}</div></div></article>;
}
function CheckRow({ item }: {
    item: Checkin;
}) {
    const details = [item.sleep && `Sono: ${item.sleep}`, item.stress && `Stress: ${item.stress}`, item.activity && `Atividade: ${item.activity}`, item.symptoms && `Sintomas: ${item.symptoms}`, item.notes].filter(Boolean).join(" · ");
    return <article className="timeline-item"><span className="time">DIA</span><div className="timeline-dot sage-dot">●</div><div className="meal"><div><span>CONTEXTO DIÁRIO</span></div><h3>Sono, stress, atividade e sintomas</h3><p>{details || "Sem detalhes adicionais."}</p></div></article>;
}
function History({ data, dates, open }: {
    data: Store;
    dates: string[];
    open: (value: Modal) => void;
}) {
    const [query, setQuery] = useState("");
    const visibleDates = dates.filter((date) => `${formatDate(date)} ${data.meals.filter((item) => item.date === date).map((item) => `${item.description} ${item.reason}`).join(" ")}`.toLowerCase().includes(query.toLowerCase()));
    return <><PageHead eyebrow="CRONOLOGIA" title="Histórico diário" subtitle="Cada registo fica associado ao respetivo dia e contexto."/><div className="history-tools"><label>Pesquisar no histórico<input value={query} onChange={(event) => setQuery(event.target.value)} placeholder="Alimento, motivo ou data"/></label><button onClick={() => open("meal")}>+ Novo registo</button></div>{visibleDates.map((date) => <section className="history-day" key={date}><div className="history-date"><span>{formatDate(date, true)}</span><b>{data.meals.filter((item) => item.date === date).length + data.checkins.filter((item) => item.date === date).length} registos</b></div><div>{data.measurements.filter((item) => item.date === date).map((item) => <article className="compact" key={item.id}><i>↗</i><div><strong>Medição corporal</strong><p>{item.weight} kg · cintura {item.waist ?? "—"} cm · anca {item.hip ?? "—"} cm · peito {item.chest ?? "—"} cm · coxa {item.thigh ?? "—"} cm</p><small>{item.note}</small></div></article>)}{data.meals.filter((item) => item.date === date).map((item) => <MealRow key={item.id} meal={item}/>)}{data.checkins.filter((item) => item.date === date).map((item) => <CheckRow key={item.id} item={item}/>)}</div></section>)}</>;
}
function Evolution({ data, rows, period, setPeriod }: {
    data: Store;
    rows: Measurement[];
    period: string;
    setPeriod: (value: string) => void;
}) {
    const sorted = [...rows].sort((a, b) => a.date.localeCompare(b.date));
    const first = sorted[0];
    const last = sorted.at(-1);
    const difference = first && last ? last.weight - first.weight : 0;
    return <><PageHead eyebrow="EVOLUÇÃO" title="Tendências e indicadores" subtitle="A leitura ganha significado com registos consistentes ao longo do tempo."/><Period value={period} setValue={setPeriod}/><div className="summary-grid"><Summary label="Medições" value={String(rows.length)} note={`nos últimos ${period} dias`}/><Summary label="Variação de peso" value={`${difference > 0 ? "+" : ""}${difference.toLocaleString("pt-PT", { maximumFractionDigits: 2 })} kg`} note={rows.length < 2 ? "A aguardar mais medições" : "do primeiro ao último registo"}/><Summary label="Dias com alimentação" value={String(new Set(data.meals.map((item) => item.date)).size)} note="com contexto registado"/><Summary label="Consistência" value={String(new Set([...data.meals.map((item) => item.date), ...data.measurements.map((item) => item.date), ...data.checkins.map((item) => item.date)]).size)} note="dias com qualquer registo"/></div><SimpleChart title="Peso" unit="kg" rows={sorted} field="weight"/><SimpleChart title="Cintura ao umbigo" unit="cm" rows={sorted} field="waist"/>{last && <section className="all-metrics"><h2>Última composição corporal</h2><div className="metrics-table"><Detail label="Anca" value={last.hip} unit="cm"/><Detail label="Peito" value={last.chest} unit="cm"/><Detail label="Coxa" value={last.thigh} unit="cm"/><Detail label="Massa sem gordura" value={last.lean} unit="kg"/><Detail label="Gordura visceral" value={last.visceral} unit=""/><Detail label="Água corporal" value={last.water} unit="%"/></div></section>}</>;
}
function SimpleChart({ title, unit, rows, field }: {
    title: string;
    unit: string;
    rows: Measurement[];
    field: "weight" | "waist";
}) {
    const values = rows.map((item) => item[field]).filter((value): value is number => typeof value === "number");
    const minimum = values.length ? Math.min(...values) : 0;
    const maximum = values.length ? Math.max(...values) : 0;
    return <section className="chart-card"><div><h2>{title}</h2><span>{values.at(-1)?.toLocaleString("pt-PT") ?? "—"} {unit}</span></div><div className="bar-chart">{rows.map((item) => { const value = item[field]; const height = value === undefined ? 0 : maximum === minimum ? 60 : 20 + ((value - minimum) / (maximum - minimum)) * 70; return <div key={item.id}><i style={{ height: `${height}%` }}><b>{value}</b></i><span>{formatDate(item.date, true)}</span></div>; })}{!rows.length && <p>Ainda não existem medições neste período.</p>}</div></section>;
}
function Report({ data, rows, period, setPeriod }: {
    data: Store;
    rows: Measurement[];
    period: string;
    setPeriod: (value: string) => void;
}) {
    const last = [...rows].sort((a, b) => a.date.localeCompare(b.date)).at(-1);
    return <><div className="screen-only"><PageHead eyebrow="CONSULTA DE ENDOCRINOLOGIA" title="Relatório de acompanhamento" subtitle="Resumo factual, organizado e sem juízos sobre os registos disponíveis."/><div className="report-actions"><Period value={period} setValue={setPeriod}/><button className="report-button" onClick={() => window.print()}>Imprimir / Guardar em PDF</button></div></div><article className="print-report"><header><div><p>DIÁRIO DE SAÚDE</p><h1>Relatório de acompanhamento</h1><span>Preparado para consulta de endocrinologia</span></div><div className="report-meta"><b>Diário pessoal</b><span>Período: últimos {period} dias</span><span>Gerado em {formatDate(TODAY)}</span></div></header><section className="clinical-note"><strong>Nota de enquadramento</strong><p>Este documento resume observações registadas pela própria pessoa. Ausência de registo não significa ausência de refeição, toma, atividade ou sintoma.</p></section><h2>1. Síntese objetiva</h2><div className="report-kpis"><Summary label="Dias documentados" value={String(new Set([...data.meals.map((item) => item.date), ...data.measurements.map((item) => item.date), ...data.checkins.map((item) => item.date)]).size)} note="qualquer tipo de registo"/><Summary label="Refeições / tomas" value={String(data.meals.length)} note="com contexto associado"/><Summary label="Medições corporais" value={String(data.measurements.length)} note="séries disponíveis"/><Summary label="Check-ins diários" value={String(data.checkins.length)} note="sono, stress e sintomas"/></div><p className="objective">Os registos disponíveis foram organizados para preservar o contexto de alimentação, sintomas, atividade, sono, medicação e suplementos, sem interpretações sobre esforço ou adesão.</p><h2>2. Medições corporais</h2><table><thead><tr><th>Data</th><th>Peso</th><th>Abdómen</th><th>Anca</th><th>Peito</th><th>Coxa</th></tr></thead><tbody>{rows.map((item) => <tr key={item.id}><td>{formatDate(item.date)}</td><td>{item.weight} kg</td><td>{item.waist ?? "—"} cm</td><td>{item.hip ?? "—"} cm</td><td>{item.chest ?? "—"} cm</td><td>{item.thigh ?? "—"} cm</td></tr>)}</tbody></table>{last && <div className="composition"><span>Gordura corporal <b>{last.fat}%</b></span><span>Massa muscular <b>{last.muscle} kg</b></span><span>Massa sem gordura <b>{last.lean} kg</b></span><span>Gordura visceral <b>{last.visceral}</b></span><span>Água corporal <b>{last.water}%</b></span></div>}<h2>3. Cronologia</h2>{data.meals.map((meal) => <div className="report-entry" key={meal.id}><b>{formatDate(meal.date)} {meal.time && `· ${meal.time}`}</b><p><strong>{meal.title}:</strong> {meal.description} Motivo: {meal.reason}. {meal.hunger && `Fome antes: ${meal.hunger}.`} {meal.satiety && `Saciedade depois: ${meal.satiety}.`}</p><small>{meal.meds && `Medicação: ${meal.meds}. `}{meal.supplements && `Suplementos: ${meal.supplements}.`}</small></div>)}<h2>4. Observações para discussão clínica</h2><ul><li>Os motivos para comer e os níveis de fome ou saciedade são opcionais e contextualizam cada refeição.</li><li>Diferenças na hora, posição ou técnica de medição devem ser registadas nas notas.</li><li>Valores de composição corporal são estimativas do equipamento e devem ser interpretados pela tendência.</li></ul><footer>Relatório gerado a partir de registos guardados localmente · Linguagem descritiva e não julgadora</footer></article></>;
}
function EntryModal({ kind, close, save }: {
    kind: Exclude<Modal, null>;
    close: () => void;
    save: (event: FormEvent<HTMLFormElement>) => void;
}) {
    const titles = { meal: "Registar refeição", measure: "Peso e medidas", medication: "Medicação e suplementos", checkin: "Como estou hoje" };
    return <div className="modal-backdrop" onMouseDown={(event) => { if (event.target === event.currentTarget)
        close(); }}><form className="modal" onSubmit={save}><div className="modal-head"><div><p>REGISTO RÁPIDO</p><h2>{titles[kind]}</h2></div><button type="button" onClick={close} aria-label="Fechar">×</button></div><div className="form-grid"><label>Data<input name="date" type="date" defaultValue={TODAY} required/></label>{kind !== "measure" && <label>Hora<input name="time" type="time"/></label>}{kind === "meal" && <MealFields />}{kind === "measure" && <MeasurementFields />}{kind === "medication" && <><label className="wide">Medicação<textarea name="meds" placeholder="Nome, dose e quantidade" required/></label><label className="wide">Suplementos<textarea name="supplements" placeholder="Nome e dose, se souberes"/></label></>}{kind === "checkin" && <CheckinFields />}</div><div className="modal-actions"><button type="button" onClick={close}>Cancelar</button><button className="report-button" type="submit">Guardar registo</button></div></form></div>;
}
function MealFields() { return <><label>Tipo de refeição<select name="title" defaultValue="Pequeno-almoço"><option>Pequeno-almoço</option><option>Almoço</option><option>Lanche</option><option>Jantar</option><option>Ceia</option><option>Outro</option></select></label><label className="wide">O que comeste?<textarea name="description" placeholder="Descrição simples dos alimentos e bebidas" required/></label><label className="wide">Quantidade aproximada<input name="amount" placeholder="Ex.: 2 fatias, 1 taça, 1 mão cheia"/></label><label>Motivo para comer<select name="reason" defaultValue="Fome">{REASONS.map((item) => <option key={item}>{item}</option>)}</select></label><label>Fome antes (opcional)<select name="hunger"><option value="">Não registar</option>{LEVELS.map((item) => <option key={item}>{item}</option>)}</select></label><label>Saciedade depois (opcional)<select name="satiety"><option value="">Não registar</option>{LEVELS.map((item) => <option key={item}>{item}</option>)}</select></label></>; }
function MeasurementFields() { return <>{[["weight", "Peso (kg)"], ["waist", "Abdómen ao umbigo (cm)"], ["hip", "Anca (cm)"], ["chest", "Peito (cm)"], ["thigh", "Coxa (cm)"], ["fat", "Gordura corporal (%)"], ["muscle", "Massa muscular (kg)"], ["lean", "Massa sem gordura (kg)"], ["visceral", "Gordura visceral"], ["water", "Água corporal (%)"]].map(([name, label], index) => <label key={name}>{label}<input name={name} inputMode="decimal" required={index === 0} placeholder="—"/></label>)}<label className="wide">Nota sobre a medição<input name="note" placeholder="Ex.: hora, posição ou equipamento"/></label></>; }
function CheckinFields() { return <><label>Sono<select name="sleep"><option value="">Não registar</option><option>Mau</option><option>Razoável</option><option>Bom</option><option>Muito bom</option></select></label><label>Stress<select name="stress"><option value="">Não registar</option>{LEVELS.map((item) => <option key={item}>{item}</option>)}</select></label><label className="wide">Atividade<input name="activity" placeholder="Ex.: caminhada 20 min ou descanso"/></label><label className="wide">Sintomas<textarea name="symptoms" placeholder="Dor, fadiga, tonturas, náuseas…"/></label><label className="wide">Outras notas<textarea name="notes" placeholder="Contexto que pode ajudar a interpretar o dia"/></label></>; }
function PageHead({ eyebrow, title, subtitle }: {
    eyebrow: string;
    title: string;
    subtitle: string;
}) { return <header className="page-head"><p>{eyebrow}</p><h1>{title}</h1><span>{subtitle}</span></header>; }
function Period({ value, setValue }: {
    value: string;
    setValue: (value: string) => void;
}) { return <label className="period">Período<select value={value} onChange={(event) => setValue(event.target.value)}><option value="7">Últimos 7 dias</option><option value="30">Últimos 30 dias</option><option value="90">Últimos 90 dias</option><option value="365">Último ano</option></select></label>; }
function Summary({ label, value, note }: {
    label: string;
    value: string;
    note: string;
}) { return <div className="summary"><span>{label}</span><strong>{value}</strong><small>{note}</small></div>; }
function Detail({ label, value, unit }: {
    label: string;
    value?: number;
    unit: string;
}) { return <div><span>{label}</span><strong>{value ?? "—"} {unit}</strong></div>; }
