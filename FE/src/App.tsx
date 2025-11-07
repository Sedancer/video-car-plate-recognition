import { useState, useEffect } from "react";
import ObservationForm from "./components/ObservationForm";
import ObservationMap from "./components/ObservationMap";
import Filters from "./components/Filters";
import type { Observation } from "./components/types";

const App: React.FC = () => {
  const [observations, setObservations] = useState<Observation[]>([]);
  const [filters, setFilters] = useState({});

  useEffect(() => {
    async function fetchObservations() {
      let url = "http://localhost:8000/observations";
      // TODO: додати фільтри до URL, наприклад ?license_plate=...
      const res = await fetch(url);
      const data = await res.json();
      setObservations(data);
    }
    fetchObservations();
  }, [filters]);

  return (
    <div className="container mx-auto p-4">
      <ObservationForm onAdded={() => setFilters({ ...filters })} />
      <Filters onFilter={setFilters} />
      <ObservationMap observations={observations} />
    </div>
  );
};

export default App;
