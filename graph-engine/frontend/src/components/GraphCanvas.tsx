import { memo, useMemo, type CSSProperties } from 'react';
import {
  Background,
  BackgroundVariant,
  Controls,
  Handle,
  MiniMap,
  Position,
  ReactFlow,
  type Edge,
  type Node,
  type NodeProps,
} from '@xyflow/react';
import { clusterColors, type ClusterId, type GraphNodeData } from '../data/mockExperiment';

type GraphMode = 'cluster' | 'demand' | 'route';

const MathNode = memo(({ data, selected }: NodeProps<Node<GraphNodeData>>) => {
  const color = data.cluster ? clusterColors[data.cluster] : '#edf3fb';
  const size = data.kind === 'depot' ? 19 : data.kind === 'hub' ? 15 : 13;
  return (
    <div className={`math-node ${data.kind} ${selected ? 'selected' : ''} ${data.dimmed ? 'dimmed' : ''}`} style={{ '--node-color': color, '--node-size': `${size + (data.demand > 20 ? 4 : 0)}px` } as CSSProperties}>
      <Handle type="target" position={Position.Top} />
      <div className="node-shape">{data.kind === 'depot' ? 'D' : data.kind === 'hub' ? 'H' : data.kind === 'producer' ? 'P' : 'B'}</div>
      <span className="node-label">{data.label}</span>
      {data.kind !== 'depot' && <span className="node-caption">{data.cluster} · q={data.demand}</span>}
      <Handle type="source" position={Position.Bottom} />
    </div>
  );
});
MathNode.displayName = 'MathNode';

const nodeTypes = { mathNode: MathNode };

type Props = {
  nodes: Node<GraphNodeData>[];
  edges: Edge[];
  activeCluster: ClusterId | null;
  mode: GraphMode;
  onNodesChange: (nodes: Node<GraphNodeData>[]) => void;
  onNodeSelect: (node: Node<GraphNodeData> | null) => void;
};

export default function GraphCanvas({ nodes, edges, activeCluster, mode, onNodesChange, onNodeSelect }: Props) {
  const visibleNodes = useMemo(() => nodes.map((node) => ({
    ...node,
    data: { ...node.data, dimmed: activeCluster !== null && node.data.cluster !== null && node.data.cluster !== activeCluster },
    style: { ...node.style, opacity: activeCluster && node.data.cluster !== activeCluster && node.data.kind !== 'depot' ? 0.18 : 1 },
  })), [nodes, activeCluster]);

  const visibleEdges = useMemo(() => edges.map((edge) => {
    const a = nodes.find((node) => node.id === edge.source);
    const b = nodes.find((node) => node.id === edge.target);
    const crossCluster = Boolean(a?.data.cluster && b?.data.cluster && a.data.cluster !== b.data.cluster);
    const isRoute = ['e-3', 'e-6', 'e-11', 'e-14', 'e-18', 'e-21', 'e-25', 'e-28'].includes(edge.id);
    const dimmed = activeCluster !== null && a?.data.cluster !== activeCluster && b?.data.cluster !== activeCluster;
    const color = mode === 'route' && isRoute ? '#43d9d0' : crossCluster ? '#73859a' : '#40536a';
    return {
      ...edge,
      animated: mode === 'route' && isRoute,
      style: { ...edge.style, stroke: color, strokeWidth: mode === 'route' && isRoute ? 3 : 1.5, opacity: dimmed ? 0.09 : crossCluster ? 0.45 : 0.82 },
    };
  }), [edges, nodes, activeCluster, mode]);

  return (
    <div className="graph-canvas">
      <ReactFlow
        nodes={visibleNodes}
        edges={visibleEdges}
        nodeTypes={nodeTypes}
        onNodesChange={(changes) => {
          const updated = nodes.map((node) => {
            const change = changes.find((item) => item.type === 'position' && item.id === node.id);
            return change?.type === 'position' && change.position ? { ...node, position: change.position } : node;
          });
          if (changes.some((change) => change.type === 'position')) onNodesChange(updated);
        }}
        onNodeClick={(_, node) => onNodeSelect(node as Node<GraphNodeData>)}
        onPaneClick={() => onNodeSelect(null)}
        fitView
        fitViewOptions={{ padding: 0.16 }}
        minZoom={0.2}
        maxZoom={1.7}
        proOptions={{ hideAttribution: true }}
        nodesDraggable
        nodesConnectable={false}
        elementsSelectable
      >
        <Background color="#263446" gap={24} size={1} variant={BackgroundVariant.Dots} />
        <MiniMap pannable zoomable nodeColor={(node) => {
          const data = node.data as GraphNodeData;
          return data.cluster ? clusterColors[data.cluster] : '#edf3fb';
        }} maskColor="rgba(6, 11, 18, .72)" />
        <Controls showInteractive={false} />
      </ReactFlow>
    </div>
  );
}
