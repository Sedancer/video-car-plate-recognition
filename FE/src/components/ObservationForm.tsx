import { useState, type FormEvent } from "react";

interface ObservationFormProps {
  onAdded?: () => void;
}

const ObservationForm: React.FC<ObservationFormProps> = ({ onAdded }) => {
  const [licensePlate, setLicensePlate] = useState("");
  const [latitude, setLatitude] = useState("");
  const [longitude, setLongitude] = useState("");
  const [timestamp, setTimestamp] = useState("");

  const handleSubmit = async (e: FormEvent) => {
    e.preventDefault();
    const obs = {
      license_plate: licensePlate,
      latitude: parseFloat(latitude),
      longitude: parseFloat(longitude),
      timestamp,
    };
    const res = await fetch("http://localhost:8000/observations", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(obs),
    });
    if (res.ok) {
      alert("Observation added");
      setLicensePlate("");
      setLatitude("");
      setLongitude("");
      setTimestamp("");
      onAdded && onAdded();
    } else {
      alert("Error adding observation");
    }
  };

  return (
    <form onSubmit={handleSubmit} className="flex flex-col gap-2 max-w-md mx-auto p-4">
      <input
        className="border p-2 rounded"
        placeholder="Номер авто"
        value={licensePlate}
        onChange={(e) => setLicensePlate(e.target.value)}
        required
      />
      <input
        className="border p-2 rounded"
        type="number"
        step="any"
        placeholder="Широта"
        value={latitude}
        onChange={(e) => setLatitude(e.target.value)}
        required
      />
      <input
        className="border p-2 rounded"
        type="number"
        step="any"
        placeholder="Довгота"
        value={longitude}
        onChange={(e) => setLongitude(e.target.value)}
        required
      />
      <input
        className="border p-2 rounded"
        type="datetime-local"
        value={timestamp}
        onChange={(e) => setTimestamp(e.target.value)}
        required
      />
      <button type="submit" className="bg-blue-500 text-white p-2 rounded hover:bg-blue-600">
        Додати подію
      </button>
    </form>
  );
};

export default ObservationForm;
