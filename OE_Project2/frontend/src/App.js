import React, { useState } from "react";
import "./App.css";
import ControlPanel from "./components/ControlPanel";
import FitnessPlot from "./components/FitnessPlot";
import Rastrigin3D from "./components/Rastrigin3D";
import axios from "axios";

function App() {
  const [params, setParams] = useState({
    population: 100,
    epochs: 200,
    mutation: 0.01,
    selection: "tournament",
    crossover: "single_point",
    mutation_method: "single_point",  // nowa opcja
    inversion: false,                 // operator inwersji
    elitism: false                    // strategia elitarna
});

  const [history, setHistory] = useState([]);
  const [best, setBest] = useState([0,0]);

  const runGA = async () => {
    try {
      const response = await axios.post("http://localhost:8000/run", params);
      setHistory(response.data.history);
      setBest(response.data.best);
    } catch(err) {
      console.error(err);
      alert("Sprawdź backend i CORS!");
    }
  };

  return (
    <div className="app-container">
      <ControlPanel params={params} setParams={setParams} runGA={runGA}/>
      <div className="main-content">
        <FitnessPlot history={history}/>
        <Rastrigin3D best={best}/>
      </div>
    </div>
  );
}

export default App;