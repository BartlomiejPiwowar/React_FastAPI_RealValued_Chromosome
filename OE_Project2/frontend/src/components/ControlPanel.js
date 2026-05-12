import React from "react";

function ControlPanel({ params, setParams, runGA }) {

  const handleChange = (e) => {
    const { name, value, type, checked } = e.target;
    setParams(prev => ({
      ...prev,
      [name]: type === "checkbox" ? checked : value
    }));
  };

  return (
    <div className="sidebar">
      <h2>GA Configuration</h2>

      <label>Population Size:</label>
      <input type="number" name="population" value={params.population} onChange={handleChange}/>

      <label>Epochs:</label>
      <input type="number" name="epochs" value={params.epochs} onChange={handleChange}/>

      <label>Mutation Probability:</label>
      <input type="number" step="0.01" min="0" max="1" name="mutation" value={params.mutation} onChange={handleChange}/>

      <label>Selection Method:</label>
      <select name="selection" value={params.selection} onChange={handleChange}>
        <option value="tournament">Tournament</option>
        <option value="roulette">Roulette</option>
        <option value="best">Best</option>
      </select>

      <label>Crossover Method:</label>
      <select name="crossover" value={params.crossover} onChange={handleChange}>
        <option value="arithmetic">Arithmetic</option>
        <option value="linear">Linear</option>
        <option value="blx_alpha">BLX-Alpha</option>
        <option value="alpha_beta">Alpha-Beta</option>
        <option value="average">Average</option>
      </select>

      <label>Mutation Method:</label>
      <select name="mutation_method" value={params.mutation_method} onChange={handleChange}>
        <option value="uniform">Uniform</option>
        <option value="gaussian">Gaussian</option>
      </select>

      <label>
        <input type="checkbox" name="elitism" checked={params.elitism} onChange={handleChange}/>
        Enable Elitism
      </label>

      <button onClick={runGA}>Run GA</button>
    </div>
  );
}

export default ControlPanel;