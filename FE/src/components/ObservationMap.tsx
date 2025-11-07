import { MapContainer, TileLayer, Marker, Popup } from "react-leaflet";
import "leaflet/dist/leaflet.css";
import L from "leaflet";

import type { Observation } from "./types";

const icon = new L.Icon({
  iconUrl:
    "https://cdnjs.cloudflare.com/ajax/libs/leaflet/1.7.1/images/marker-icon.png",
  iconSize: [25, 41],
  iconAnchor: [12, 41],
});

interface ObservationMapProps {
  observations: Observation[];
}

const ObservationMap: React.FC<ObservationMapProps> = ({ observations }) => {
  return (
    <MapContainer
      center={[52.28878580, -1.5178763]}
      zoom={12}
      style={{ height: "400px", width: "100%" }}
      className="my-4"
    >
      <TileLayer
        attribution="&copy; OpenStreetMap contributors"
        url="https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png"
      />
      {observations.map((obs) => (
        <Marker key={obs.id} position={[obs.latitude, obs.longitude]} icon={icon}>
          <Popup>
            {obs.vehicle.license_plate}
            <br />
            {new Date(obs.timestamp).toLocaleString()}
          </Popup>
        </Marker>
      ))}
    </MapContainer>
  );
};

export default ObservationMap;
