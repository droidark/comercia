import type { Edge, Node } from '@xyflow/react';

export type ClusterId = 'C-01' | 'C-02' | 'C-03' | 'C-04';
export type GraphNodeData = {
  label: string;
  kind: 'depot' | 'producer' | 'buyer' | 'hub';
  cluster: ClusterId | null;
  demand: number;
  capacity?: number;
  dimmed?: boolean;
  x?: number;
  y?: number;
};
export type MathObject = {
  id: string;
  symbol: string;
  name: string;
  type: string;
  dimensions: string;
  status: 'validado' | 'advertencia';
  details: string;
};
export type TraceEvent = {
  time: string;
  level: 'info' | 'warn';
  title: string;
  detail: string;
};

export const clusterColors: Record<ClusterId, string> = {
  'C-01': '#43d9d0',
  'C-02': '#6d91ff',
  'C-03': '#bb8cff',
  'C-04': '#f3a35d',
};

const rawNodes: Array<{ id: string; x: number; y: number; cluster: ClusterId | null; kind: GraphNodeData['kind']; demand: number }> = [
  { id: 'D0', x: 440, y: 260, cluster: null, kind: 'depot', demand: 0 },
  { id: 'P01', x: 105, y: 80, cluster: 'C-01', kind: 'producer', demand: 18 },
  { id: 'P02', x: 195, y: 45, cluster: 'C-01', kind: 'producer', demand: 24 },
  { id: 'B01', x: 285, y: 100, cluster: 'C-01', kind: 'buyer', demand: 17 },
  { id: 'B02', x: 165, y: 175, cluster: 'C-01', kind: 'buyer', demand: 12 },
  { id: 'H01', x: 315, y: 205, cluster: 'C-01', kind: 'hub', demand: 0 },
  { id: 'P03', x: 620, y: 65, cluster: 'C-02', kind: 'producer', demand: 21 },
  { id: 'P04', x: 735, y: 115, cluster: 'C-02', kind: 'producer', demand: 16 },
  { id: 'B03', x: 835, y: 60, cluster: 'C-02', kind: 'buyer', demand: 14 },
  { id: 'B04', x: 790, y: 190, cluster: 'C-02', kind: 'buyer', demand: 22 },
  { id: 'H02', x: 650, y: 220, cluster: 'C-02', kind: 'hub', demand: 0 },
  { id: 'P05', x: 120, y: 400, cluster: 'C-03', kind: 'producer', demand: 28 },
  { id: 'P06', x: 235, y: 370, cluster: 'C-03', kind: 'producer', demand: 19 },
  { id: 'B05', x: 315, y: 450, cluster: 'C-03', kind: 'buyer', demand: 25 },
  { id: 'B06', x: 180, y: 530, cluster: 'C-03', kind: 'buyer', demand: 15 },
  { id: 'H03', x: 395, y: 500, cluster: 'C-03', kind: 'hub', demand: 0 },
  { id: 'P07', x: 625, y: 390, cluster: 'C-04', kind: 'producer', demand: 20 },
  { id: 'P08', x: 745, y: 365, cluster: 'C-04', kind: 'producer', demand: 13 },
  { id: 'B07', x: 850, y: 430, cluster: 'C-04', kind: 'buyer', demand: 26 },
  { id: 'B08', x: 735, y: 535, cluster: 'C-04', kind: 'buyer', demand: 18 },
  { id: 'H04', x: 565, y: 510, cluster: 'C-04', kind: 'hub', demand: 0 },
];

export const initialNodes: Node<GraphNodeData>[] = rawNodes.map((node) => ({
  id: node.id,
  position: { x: node.x, y: node.y },
  type: 'mathNode',
  data: {
    label: node.id,
    kind: node.kind,
    cluster: node.cluster,
    demand: node.demand,
    capacity: node.kind === 'hub' ? 85 : undefined,
    x: node.x,
    y: node.y,
  },
}));

const rawEdges: Array<[string, string, number]> = [
  ['D0', 'P01', 115], ['D0', 'P02', 95], ['P01', 'B01', 42], ['P02', 'B01', 36], ['P01', 'B02', 28], ['B01', 'H01', 31], ['B02', 'H01', 25],
  ['D0', 'P03', 130], ['D0', 'P04', 144], ['P03', 'B03', 36], ['P04', 'B03', 41], ['P04', 'B04', 32], ['B03', 'H02', 39], ['B04', 'H02', 28],
  ['D0', 'P05', 125], ['D0', 'P06', 118], ['P05', 'B05', 34], ['P06', 'B05', 37], ['P05', 'B06', 29], ['B05', 'H03', 33], ['B06', 'H03', 38],
  ['D0', 'P07', 139], ['D0', 'P08', 132], ['P07', 'B07', 35], ['P08', 'B07', 31], ['P08', 'B08', 27], ['B07', 'H04', 33], ['B08', 'H04', 36],
  ['H01', 'H02', 105], ['H02', 'H04', 95], ['H04', 'H03', 102], ['H03', 'H01', 117],
];

export const initialEdges: Edge[] = rawEdges.map(([source, target, cost], index) => ({
  id: `e-${index + 1}`,
  source,
  target,
  label: `$${cost}`,
  type: 'smoothstep',
  animated: false,
  style: { stroke: '#40536a', strokeWidth: 1.6 },
  labelStyle: { fill: '#94a6ba', fontSize: 10 },
  labelBgStyle: { fill: '#111925', fillOpacity: 0.9 },
}));

export const clusterSummary: Array<{ id: ClusterId; nodes: number; demand: number; intraCost: number; modularity: number }> = [
  { id: 'C-01', nodes: 5, demand: 71, intraCost: 2180, modularity: 0.19 },
  { id: 'C-02', nodes: 5, demand: 73, intraCost: 1920, modularity: 0.18 },
  { id: 'C-03', nodes: 5, demand: 87, intraCost: 2470, modularity: 0.21 },
  { id: 'C-04', nodes: 5, demand: 77, intraCost: 1610, modularity: 0.13 },
];

export const objectiveBreakdown = [
  { name: 'Cliente', weight: 0.35, value: 7840, color: '#43d9d0' },
  { name: 'Productor', weight: 0.2, value: 3110, color: '#bb8cff' },
  { name: 'Transporte', weight: 0.35, value: 5980, color: '#f3a35d' },
  { name: 'Comisión', weight: 0.1, value: 1490, color: '#6d91ff' },
];

export const convergence = [
  { iteration: 0, objective: 24100 }, { iteration: 1, objective: 22900 }, { iteration: 2, objective: 21800 },
  { iteration: 3, objective: 22000 }, { iteration: 4, objective: 20700 }, { iteration: 5, objective: 20100 },
  { iteration: 6, objective: 20500 }, { iteration: 7, objective: 19100 }, { iteration: 8, objective: 18900 },
  { iteration: 9, objective: 18200 }, { iteration: 10, objective: 18500 }, { iteration: 11, objective: 17600 },
  { iteration: 12, objective: 17200 }, { iteration: 13, objective: 17000 }, { iteration: 14, objective: 16600 },
  { iteration: 15, objective: 16200 }, { iteration: 16, objective: 15800 }, { iteration: 17, objective: 15500 },
];

export const mathObjects: MathObject[] = [
  { id: 'obj-graph', symbol: 'G', name: 'G = (V, E, w)', type: 'Grafo dirigido ponderado', dimensions: '|V| = 21 · |E| = 33', status: 'validado', details: 'Pesos positivos; dirección productor → comprador/hub; cada arco conserva unidad monetaria.' },
  { id: 'obj-partition', symbol: 'Π', name: 'Π = {C₁, …, C₄}', type: 'Partición de vértices', dimensions: 'k = 4 · modularidad Q = 0.71', status: 'validado', details: 'Los clústeres son disjuntos y cubren todos los nodos operativos, excluyendo el depósito.' },
  { id: 'obj-distance', symbol: 'D', name: 'Dᵍ(u, v)', type: 'Matriz de caminos mínimos', dimensions: '21 × 21 · costo acumulado', status: 'validado', details: 'Calculada sobre la versión dirigida del grafo; valores infinitos indican pares inalcanzables.' },
  { id: 'obj-objective', symbol: 'J', name: 'J(x) = Σ wᵢJᵢ(x)', type: 'Función multiobjetivo escalarizada', dimensions: '4 componentes · Σwᵢ = 1', status: 'validado', details: 'Componentes: beneficio al cliente, ingreso del productor, transporte y comisión de plataforma.' },
  { id: 'obj-laplacian', symbol: 'L', name: 'L = D − W', type: 'Laplaciano del grafo', dimensions: '21 × 21 · simetrizado para diagnóstico', status: 'advertencia', details: 'Se muestra solo para exploración estructural; no participa en el objetivo logístico del mock.' },
];

export const initialTrace: TraceEvent[] = [
  { time: '00:00.4', level: 'info', title: 'Grafo validado', detail: '21 nodos · 33 aristas · esquema mock/v1' },
  { time: '00:01.2', level: 'info', title: 'Partición calculada', detail: '4 comunidades · modularidad ilustrativa 0.71' },
  { time: '00:02.8', level: 'warn', title: 'Capacidad cercana al límite', detail: 'Hub H03: utilización ilustrativa 92%' },
];

export const formatCurrency = (value: number) =>
  new Intl.NumberFormat('es-MX', { style: 'currency', currency: 'MXN', maximumFractionDigits: 0 }).format(value);
