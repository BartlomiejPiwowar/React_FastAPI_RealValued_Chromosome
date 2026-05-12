import React from "react";
import Plot from "react-plotly.js";

function Rastrigin3D({ best }) {
  const step = 0.2;
  const x = [], y = [], Z = [];

  for(let xi=-5.12; xi<=5.12; xi+=step) x.push(xi);
  for(let yi=-5.12; yi<=5.12; yi+=step) y.push(yi);

  for(let i=0; i<x.length; i++){
    const row = [];
    for(let j=0; j<y.length; j++){
      row.push(20 + (x[i]*x[i]-10*Math.cos(2*Math.PI*x[i])) + (y[j]*y[j]-10*Math.cos(2*Math.PI*y[j])));
    }
    Z.push(row);
  }

  const zBest = 20 + (best[0]*best[0]-10*Math.cos(2*Math.PI*best[0])) + (best[1]*best[1]-10*Math.cos(2*Math.PI*best[1]));

  return (
    <Plot
      data={[
        { z: Z, x: x, y: y, type: "surface", colorscale: "Viridis", opacity: 0.8 },
        { x: [best[0]], y: [best[1]], z: [zBest], type: "scatter3d", mode: "markers", marker: { color: "red", size: 5 }, name: "GA Minimum" }
      ]}
      layout={{
        // 1. Używamy obiektu dla tytułu, aby ustawić jego pozycję (yref: 'container')
        title: {
          text: "Rastrigin Function + GA Minimum",
          font: { size: 18 },
          yref: 'container',
          y: 0.95 // Przesunięcie tytułu nieco wyżej
        },
        // 2. Dodajemy marginesy, aby zrobić miejsce na tytuł (t: 80 to górny margines)
        margin: { t: 80, b: 40, l: 40, r: 40 },
        autosize: true
      }}
      style={{ width: "100%", height: "100%" }}
      useResizeHandler={true}
    />
  );
}

export default Rastrigin3D;