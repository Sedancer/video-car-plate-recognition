import { useState } from "react";

interface FiltersProps {
  onFilter: (filters: {
    licensePlate?: string;
    dateFrom?: string;
    dateTo?: string;
    radius?: string;
  }) => void;
}

const Filters: React.FC<FiltersProps> = ({ onFilter }) => {
  const [licensePlate, setLicensePlate] = useState("");
  const [dateFrom, setDateFrom] = useState("");
  const [dateTo, setDateTo] = useState("");
  const [radius, setRadius] = useState("");

  return (
    <div className="flex gap-2 flex-wrap max-w-md mx-auto p-4">
      <input
        placeholder="Номер авто"
        className="border p-2 rounded flex-grow"
        value={licensePlate}
        onChange={(e) => setLicensePlate(e.target.value)}
      />
      <input
        type="date"
        className="border p-2 rounded"
        value={dateFrom}
        onChange={(e) => setDateFrom(e.target.value)}
      />
      <input
        type="date"
        className="border p-2 rounded"
        value={dateTo}
        onChange={(e) => setDateTo(e.target.value)}
      />
      <input
        type="number"
        placeholder="Радіус (км)"
        className="border p-2 rounded w-24"
        value={radius}
        onChange={(e) => setRadius(e.target.value)}
      />
      <button
        className="bg-blue-500 text-white px-4 rounded hover:bg-blue-600"
        onClick={() => onFilter({ licensePlate, dateFrom, dateTo, radius })}
      >
        Фільтрувати
      </button>
    </div>
  );
};

export default Filters;
