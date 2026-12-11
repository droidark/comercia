import { useEffect, useMemo, useState } from 'react';
import type { Edge, Node } from '@xyflow/react';
import {
  Activity, AlertTriangle, ArrowDownToLine, Braces, ChartNoAxesCombined,
  Check, ChevronDown, CircleHelp, Database, Network,
  Play, RotateCcw, Search, Settings2, Sigma, Sparkles, SquareFunction,
} from 'lucide-react';
import {
  Area, AreaChart, CartesianGrid, ResponsiveContainer, Tooltip, XAxis, YAxis,
} from 'recharts';
import GraphCanvas from './components/GraphCanvas';
import { createDebugRun, getHealth } from './api';
import {
  clusterColors, clusterSummary, convergence, formatCurrency, initialEdges,
  initialNodes, initialTrace, mathObjects, objectiveBreakdown,
  type ClusterId, type GraphNodeData, type TraceEvent,
} from './data/mockExperiment';

type TabId = 'overview' | 'graph' | 'algorithms' | 'objects' | 'datasets';
type GraphMode = 'cluster' | 'demand' | 'route';

const navItems: Array<{ id: TabId; label: string; icon: typeof Activity }> = [
  { id: 'overview', label: 'Vista general', icon: ChartNoAxesCombined },
  { id: 'graph', label: 'Explorador de grafos', icon: Network },
  { id: 'algorithms', label: 'Algoritmos', icon: Settings2 },
  { id: 'objects', label: 'Objetos matemáticos', icon: Sigma },
  { id: 'datasets', label: 'Datasets', icon: Database },
];
const clusterEntries = Object.entries(clusterColors) as Array<[ClusterId, string]>;

function MetricCard({ label, symbol, value, hint, accent }: { label: string; symbol: string; value: string; hint: string; accent?: string }) {
  return <article className="metric-card"><div className="metric-label">{label}<span>{symbol}</span></div><div className="metric-value" style={accent ? { color: accent } : undefined}>{value}</div><div className="metric-hint">{hint}</div></article>;
}

function App() {
  const [activeTab, setActiveTab] = useState<TabId>('overview');
  const [nodes, setNodes] = useState<Node<GraphNodeData>[]>(initialNodes);
  const [edges] = useState<Edge[]>(initialEdges);
  const [activeCluster, setActiveCluster] = useState<ClusterId | null>(null);
  const [mode, setMode] = useState<GraphMode>('cluster');
  const [selectedNode, setSelectedNode] = useState<Node<GraphNodeData> | null>(null);
  const [running, setRunning] = useState(false);
  const [runCount, setRunCount] = useState(0);
  const [trace, setTrace] = useState<TraceEvent[]>(initialTrace);
  const [toast, setToast] = useState('');
  const [search, setSearch] = useState('');
  const [apiOnline, setApiOnline] = useState(false);
  const [lastObjective, setLastObjective] = useState<number | null>(null);

  const density = useMemo(() => (edges.length / (nodes.length * (nodes.length - 1))).toFixed(3), [edges.length, nodes.length]);
  const totalObjective = lastObjective ?? 18420;

  useEffect(() => {
    getHealth().then(() => setApiOnline(true)).catch(() => setApiOnline(false));
  }, []);

  const notify = (message: string) => {
    setToast(message);
    window.setTimeout(() => setToast(''), 2600);
  };

  const runExperiment = async () => {
    if (running) return;
    setRunning(true);
    try {
      const result = await createDebugRun();
      setApiOnline(true);
      setLastObjective(result.objective_mxn);
      setRunning(false);
      setRunCount((count) => count + 1);
      const event: TraceEvent = { time: 'API', level: 'info', title: 'Corrida sintética recibida', detail: `${result.execution_id.slice(0, 8)} · sin solver · no verificada` };
      setTrace((current) => [event, ...current].slice(0, 5));
      notify(result.message);
    } catch {
      setApiOnline(false);
      notify('No fue posible conectar con FastAPI en el puerto 8000.');
    } finally {
      setRunning(false);
    }
  };

  const exportMock = () => {
    const payload = { experiment_id: 'EXP-042', data_mode: 'mock', nodes, edges, metrics: { vertices: nodes.length, edges: edges.length, density: Number(density), objective_mxn: totalObjective }, trace };
    const url = URL.createObjectURL(new Blob([JSON.stringify(payload, null, 2)], { type: 'application/json' }));
    const anchor = document.createElement('a');
    anchor.href = url;
    anchor.download = 'comercia-exp-042-mock.json';
    anchor.click();
    URL.revokeObjectURL(url);
    notify('Snapshot mock exportado en JSON.');
  };

  const selectedTitle = navItems.find((item) => item.id === activeTab)?.label ?? 'Vista general';

  return (
    <div className="app-shell">
      <aside className="sidebar">
        <div className="brand"><div className="brand-mark"><Sigma size={21} /></div><div><b>ComercIA</b><small>Math Engine · Debugger</small></div></div>
        <div className="nav-label">MOTOR MATEMÁTICO</div>
        <nav className="side-nav" aria-label="Secciones del depurador">
          {navItems.map(({ id, label, icon: Icon }) => <button key={id} className={activeTab === id ? 'nav-item active' : 'nav-item'} onClick={() => setActiveTab(id)}><Icon size={17} /><span>{label}</span></button>)}
        </nav>
        <div className="nav-label session-label">SESIÓN ACTUAL</div>
        <button className="nav-item session-item" onClick={() => notify('EXP-042 · experimento de demostración')}><Activity size={17} /><span>Experimento EXP-042</span><span className="session-dot" /></button>
        <div className="sidebar-bottom"><div className="engine-state"><span className="state-dot" /> API {apiOnline ? 'conectada' : 'desconectada'}</div><span>Datos sintéticos · esquema debug/v1</span></div>
      </aside>

      <main className="main-area">
        <header className="topbar"><div className="breadcrumbs">ComercIA <span>/</span> <strong>{selectedTitle}</strong></div><div className="topbar-actions"><span className="demo-pill"><i /> MODO DEMO</span><button className="icon-button" aria-label="Ayuda" onClick={() => notify('Este panel usa datos simulados y no persiste corridas.')}><CircleHelp size={17} /></button><div className="user-avatar">OE</div></div></header>

        <div className="page-content">
          <section className="page-heading"><div><div className="eyebrow">DEPURACIÓN DEL MOTOR · EXP-042</div><h1>Explorador matemático</h1><p>Inspecciona el grafo, sus métricas, las restricciones y los objetos generados por cada experimento.</p></div><div className="heading-actions"><button className="button secondary" onClick={exportMock}><ArrowDownToLine size={15} /> Exportar snapshot</button><button className="button primary" onClick={runExperiment} disabled={running}><Play size={14} fill="currentColor" /> {running ? 'Ejecutando demo…' : 'Ejecutar demo'}</button></div></section>

          <div className="mock-banner"><Sparkles size={16} /><span><b>Datos de demostración.</b> FastAPI expone una ejecución sintética para probar el contrato frontend/backend. No invoca un solver ni representa un benchmark real.</span></div>

          {activeTab === 'overview' && <>
            <section className="metrics-grid" aria-label="Métricas del grafo">
              <MetricCard label="Nodos" symbol="|V|" value={String(nodes.length)} hint="4 tipos · 1 depósito" />
              <MetricCard label="Aristas" symbol="|E|" value={String(edges.length)} hint="arcos dirigidos mock" />
              <MetricCard label="Clústeres" symbol="k" value="4" hint="partición ilustrativa" accent="#a991ff" />
              <MetricCard label="Densidad" symbol="ρ" value={density} hint="grafo disperso" />
              <MetricCard label="Objetivo J(x)" symbol="Σ wᵢJᵢ" value={formatCurrency(totalObjective)} hint={runCount ? 'demo simulada · sin verificación' : '↓ 8.6% vs baseline mock'} accent="#63de9d" />
            </section>

            <section className="primary-grid">
              <article className="panel graph-panel">
                <div className="panel-heading"><div><h2>Grafo operativo</h2><p>Aristas = rutas candidatas · etiqueta = costo MXN de ejemplo</p></div><div className="graph-tools"><label className="select-wrap"><span className="sr-only">Modo de visualización</span><select value={mode} onChange={(event) => setMode(event.target.value as GraphMode)}><option value="cluster">Color por clúster</option><option value="demand">Tamaño por demanda</option><option value="route">Ruta seleccionada</option></select><ChevronDown size={13} /></label><button className="small-button" onClick={() => { setActiveCluster(null); setSelectedNode(null); notify('Vista completa restaurada.'); }}><RotateCcw size={13} /> Centrar</button></div></div>
                <GraphCanvas nodes={nodes} edges={edges} activeCluster={activeCluster} mode={mode} onNodesChange={setNodes} onNodeSelect={setSelectedNode} />
                <div className="graph-footer"><div className="legend">{clusterEntries.map(([id, color]) => <button key={id} className={activeCluster === id ? 'legend-item chosen' : 'legend-item'} onClick={() => setActiveCluster(activeCluster === id ? null : id)}><i style={{ backgroundColor: color }} />{id}</button>)}<span className="legend-item depot-legend"><i />Depósito</span></div><span className="graph-hint">Arrastra nodos · clic para inspeccionar</span></div>
              </article>

              <div className="right-stack">
                <article className="panel chart-panel"><div className="panel-heading"><div><h2>Convergencia de J(x)</h2><p>Valor ilustrativo por iteración</p></div><span className="tiny-tag">18 iter.</span></div><div className="chart-area"><ResponsiveContainer width="100%" height="100%"><AreaChart data={convergence} margin={{ top: 7, right: 6, left: -18, bottom: 0 }}><defs><linearGradient id="objectiveFill" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stopColor="#43d9d0" stopOpacity={0.25} /><stop offset="100%" stopColor="#43d9d0" stopOpacity={0} /></linearGradient></defs><CartesianGrid stroke="#233144" strokeDasharray="3 4" vertical={false} /><XAxis dataKey="iteration" tick={{ fill: '#8192a5', fontSize: 10 }} axisLine={false} tickLine={false} /><YAxis tick={{ fill: '#8192a5', fontSize: 10 }} axisLine={false} tickLine={false} tickFormatter={(value: number) => `${Math.round(value / 1000)}k`} /><Tooltip contentStyle={{ background: '#111925', border: '1px solid #31445a', borderRadius: 8, color: '#e9f0f8', fontSize: 11 }} formatter={(value) => [formatCurrency(Number(value)), 'J(x)']} labelFormatter={(label) => `Iteración ${label}`} /><Area type="monotone" dataKey="objective" stroke="#43d9d0" strokeWidth={2.3} fill="url(#objectiveFill)" activeDot={{ r: 4, fill: '#43d9d0', stroke: '#10202a' }} /></AreaChart></ResponsiveContainer></div></article>

                <article className="panel objective-panel"><div className="panel-heading"><div><h2>Función objetivo</h2><p>Desglose multiobjetivo · Σ wᵢ = 1</p></div><button className="tiny-icon-button" aria-label="Detalle de la función objetivo" onClick={() => setActiveTab('algorithms')}><SquareFunction size={15} /></button></div><div className="objective-rows">{objectiveBreakdown.map((item) => <div className="objective-row" key={item.name}><div className="objective-label"><span>{item.name} <small>w={item.weight.toFixed(2)}</small></span><b>{formatCurrency(item.value)}</b></div><div className="progress-track"><span style={{ width: `${Math.round(item.value / 8500 * 100)}%`, backgroundColor: item.color }} /></div></div>)}</div><div className="objective-total"><span>J(x) mock</span><b>{formatCurrency(totalObjective)}</b></div></article>
              </div>
            </section>

            <section className="lower-grid">
              <article className="panel cluster-panel"><div className="panel-heading"><div><h2>Partición de nodos</h2><p>Filtra el grafo por comunidad</p></div><button className="text-button" onClick={() => setActiveCluster(null)}>Ver todos</button></div><div className="table-scroll"><table><thead><tr><th>Clúster</th><th>Nodos</th><th>Demanda</th><th>Costo interno</th><th>Q</th></tr></thead><tbody>{clusterSummary.map((cluster) => <tr key={cluster.id} className={activeCluster === cluster.id ? 'selected-row' : ''} onClick={() => setActiveCluster(activeCluster === cluster.id ? null : cluster.id)}><td><span className="cluster-name"><i style={{ background: clusterColors[cluster.id] }} />{cluster.id}</span></td><td>{cluster.nodes}</td><td>{cluster.demand}</td><td>{formatCurrency(cluster.intraCost)}</td><td>{cluster.modularity.toFixed(2)}</td></tr>)}</tbody></table></div><div className="table-footnote">Q total ilustrativa = 0.71 · no calculada por un solver</div></article>

              <article className="panel object-panel"><div className="panel-heading"><div><h2>Objetos matemáticos</h2><p>Estructuras y verificaciones de EXP-042</p></div><button className="text-button" onClick={() => setActiveTab('objects')}>Catálogo <ChevronDown size={13} /></button></div><div className="object-list">{mathObjects.slice(0, 4).map((object) => <button className="object-row" key={object.id} onClick={() => { setActiveTab('objects'); setSearch(object.name); }}><span className="object-symbol">{object.symbol}</span><span className="object-copy"><b>{object.name}</b><small>{object.type} · {object.dimensions}</small></span><span className={`object-status ${object.status === 'advertencia' ? 'warning' : ''}`}>{object.status === 'validado' ? <Check size={13} /> : <AlertTriangle size={13} />}</span></button>)}</div></article>

              <article className="panel trace-panel"><div className="panel-heading"><div><h2>Traza de ejecución</h2><p>Eventos locales del mock</p></div><span className="tiny-tag">{trace.length} eventos</span></div><div className="trace-list">{trace.map((event, index) => <div className="trace-row" key={`${event.time}-${index}`}><time>{event.time}</time><i className={`trace-dot ${event.level}`} /><div><b>{event.title}</b><small>{event.detail}</small></div></div>)}</div><div className="trace-foot"><span><i /> Instrumentación UI activa</span><span>sin conexión API</span></div></article>
            </section>
            {selectedNode && <aside className="inspector"><div className="inspector-head"><div><span className="eyebrow">INSPECTOR DE NODO</span><h3>{selectedNode.data.label}</h3></div><button className="tiny-icon-button" onClick={() => setSelectedNode(null)} aria-label="Cerrar inspector">×</button></div><dl><div><dt>Tipo</dt><dd>{selectedNode.data.kind}</dd></div><div><dt>Clúster</dt><dd>{selectedNode.data.cluster ?? '—'}</dd></div><div><dt>Demanda mock</dt><dd>{selectedNode.data.demand}</dd></div><div><dt>Coordenada de canvas</dt><dd>({Math.round(selectedNode.position.x)}, {Math.round(selectedNode.position.y)})</dd></div></dl><p>Estos datos solo viven en estado local; no se persisten.</p></aside>}
          </>}

          {activeTab === 'graph' && <section className="full-view-panel panel"><div className="panel-heading"><div><h2>Explorador de grafos</h2><p>Inspección topológica y geométrica de la instancia mock</p></div><div className="graph-tools"><select value={mode} onChange={(event) => setMode(event.target.value as GraphMode)}><option value="cluster">Color por clúster</option><option value="demand">Tamaño por demanda</option><option value="route">Ruta seleccionada</option></select><button className="small-button" onClick={() => setActiveCluster(null)}><RotateCcw size={13} /> Restablecer filtros</button></div></div><div className="explorer-summary"><span><b>|V|</b> {nodes.length}</span><span><b>|E|</b> {edges.length}</span><span><b>ρ</b> {density}</span><span><b>Tipo</b> dirigido y ponderado</span><span><b>Pesos</b> costo MXN mock</span></div><GraphCanvas nodes={nodes} edges={edges} activeCluster={activeCluster} mode={mode} onNodesChange={setNodes} onNodeSelect={setSelectedNode} /><div className="graph-footer"><div className="legend">{clusterEntries.map(([id, color]) => <button key={id} className="legend-item" onClick={() => setActiveCluster(activeCluster === id ? null : id)}><i style={{ backgroundColor: color }} />{id}</button>)}</div><span className="graph-hint">Los pesos no representan costos reales.</span></div></section>}

          {activeTab === 'algorithms' && <section className="full-view-panel panel"><div className="panel-heading"><div><h2>Configuración del experimento</h2><p>Parámetros mock para inspeccionar el flujo que expondrá el backend</p></div><span className="tiny-tag">solo demo</span></div><div className="config-grid"><label>Problema<select defaultValue="cvrptw"><option value="cvrptw">CVRPTW · mock</option><option value="assignment">Asignación bipartita · mock</option><option value="cluster">Agrupamiento · mock</option></select></label><label>Algoritmo<select defaultValue="leiden"><option value="leiden">Leiden · mock</option><option value="louvain">Louvain · mock</option><option value="spectral">Espectral · mock</option></select></label><label>Semilla<input type="number" defaultValue={42} min={0} /></label><label>Tiempo límite<input type="number" defaultValue={30} min={1} /><small>segundos ilustrativos</small></label><label>Peso cliente<input type="number" defaultValue={0.35} step={0.05} /></label><label>Peso productor<input type="number" defaultValue={0.2} step={0.05} /></label><label>Peso transporte<input type="number" defaultValue={0.35} step={0.05} /></label><label>Peso comisión<input type="number" defaultValue={0.1} step={0.05} /></label></div><div className="mock-note"><AlertTriangle size={16} /> Estos controles no invocan un solver. Los pesos mostrados son de demostración y pueden no corresponder a una instancia validada.</div><button className="button primary" onClick={runExperiment} disabled={running}><Play size={14} /> {running ? 'Ejecutando demo…' : 'Ejecutar demo'}</button></section>}

          {activeTab === 'objects' && <section className="full-view-panel panel"><div className="panel-heading"><div><h2>Catálogo de objetos matemáticos</h2><p>Inspecciona dominio, dimensiones, invariantes y estado de validación</p></div><div className="search-input"><Search size={15} /><input value={search} onChange={(event) => setSearch(event.target.value)} placeholder="Buscar objeto…" /></div></div><div className="catalog-grid">{mathObjects.filter((object) => `${object.name} ${object.type} ${object.details}`.toLowerCase().includes(search.toLowerCase())).map((object) => <article className="catalog-card" key={object.id}><div className="catalog-top"><span className="object-symbol large">{object.symbol}</span><span className={`object-status ${object.status === 'advertencia' ? 'warning' : ''}`}>{object.status === 'validado' ? '✓ Validado mock' : '△ Advertencia'}</span></div><h3>{object.name}</h3><p className="catalog-type">{object.type}</p><span className="dimension-tag">{object.dimensions}</span><p className="catalog-details">{object.details}</p><button className="text-button" onClick={() => notify(`${object.name} · inspección mock`)}>Inspeccionar <ChevronDown size={13} /></button></article>)}</div></section>}

          {activeTab === 'datasets' && <section className="full-view-panel panel"><div className="panel-heading"><div><h2>Datasets y procedencia</h2><p>Los datasets de benchmark y los datos operativos deben conservarse separados</p></div><span className="demo-pill"><i /> SIN DATOS REALES</span></div><div className="dataset-table"><table><thead><tr><th>Fuente</th><th>Uso en el depurador</th><th>Geometría</th><th>Estado</th><th>Procedencia</th></tr></thead><tbody><tr><td><b>Mock EXP-042</b><small>dataset local generado en código</small></td><td>Demostrar interacción de la UI</td><td>Coordenadas de canvas artificiales</td><td><span className="status-chip">Activo</span></td><td>Sin datos externos</td></tr><tr><td><b>Solomon / C101</b><small>VRPTW benchmark</small></td><td>Pruebas reproducibles de ruteo</td><td>X/Y planos; no son latitud/longitud</td><td><span className="status-chip pending">Pendiente de integración</span></td><td>Benchmark público</td></tr><tr><td><b>Li &amp; Lim PDPTW</b><small>pickup and delivery</small></td><td>Instancias de recolección y entrega</td><td>Coordenadas de benchmark</td><td><span className="status-chip pending">Pendiente de integración</span></td><td>Benchmark público</td></tr><tr><td><b>OpenStreetMap</b><small>red vial</small></td><td>Construcción de red y distancias de camino</td><td>Geografía vial</td><td><span className="status-chip pending">Pendiente de integración</span></td><td>ODbL · revisar atribución</td></tr><tr><td><b>Datos operativos</b><small>piloto de ComercIA</small></td><td>Experimentos autorizados y anonimizados</td><td>Depende de fuente y consentimiento</td><td><span className="status-chip pending">No conectado</span></td><td>No se cargan en este mock</td></tr></tbody></table></div><div className="mock-note"><Database size={16} /> No se incluyeron pedidos, ubicaciones ni métricas reales. La interfaz únicamente muestra datos sintéticos para desarrollo.</div></section>}

          <footer className="page-footer"><span><Braces size={13} /> React + TypeScript · FastAPI: {apiOnline ? 'conectada' : 'desconectada'}</span><span>EXP-042 · datos sintéticos</span></footer>
        </div>
      </main>
      {toast && <div className="toast" role="status">{toast}</div>}
    </div>
  );
}

export default App;
