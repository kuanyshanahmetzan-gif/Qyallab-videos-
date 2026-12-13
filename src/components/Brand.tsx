import { AbsoluteFill } from "remotion";
import { fontFamily } from "../font";

/** Жоғарғы бұрыштағы арна белгісі (су белгісі). */
export const Brand: React.FC<{ text: string; accent: string }> = ({ text, accent }) => (
  <AbsoluteFill style={{ alignItems: "flex-start", padding: "110px 60px" }}>
    <div
      style={{
        fontFamily,
        fontWeight: 800,
        fontSize: 40,
        color: "white",
        padding: "10px 24px",
        borderRadius: 16,
        background: "rgba(0,0,0,0.35)",
        borderLeft: `8px solid ${accent}`,
      }}
    >
      {text}
    </div>
  </AbsoluteFill>
);
