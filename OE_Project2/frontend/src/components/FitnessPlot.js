import React from "react";
import Plot from "react-plotly.js";

function FitnessPlot({ history }) {
  return (
    <div className="plot-card">
      <Plot
        data={[
          { 
            x: history.map((_, i) => i), 
            y: history, 
            type: "scatter", 
            mode: "lines", 
            name: "fitness",
            line: { color: '#17BECF' }
          }
        ]}
        layout={{
          // Usunięto width: "100%" - responsywność zapewnia useResizeHandler + style
          autosize: true,
          title: {
            text: "Fitness over Epochs",
            font: { size: 18 }
          },
          margin: { t: 60, b: 50, l: 60, r: 30 }, // t: 60 robi miejsce na tytuł
          xaxis: { title: "Epoch" },
          yaxis: { title: "Fitness Value" }
        }}
        style={{ width: "100%", height: "100%" }}
        useResizeHandler={true}
      />
    </div>
  );
}

export default FitnessPlot;