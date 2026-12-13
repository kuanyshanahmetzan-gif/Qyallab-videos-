import { AbsoluteFill, spring, useCurrentFrame, useVideoConfig } from "remotion";
import { fontFamily } from "../font";
import type { Subtitle } from "../schema";

/**
 * Субтитрлер. Уақыттары видеоның басынан бастап секундпен есептеледі
 * (дауыс та 0-ші секундтан басталады).
 * TikTok батырмалары жаппауы үшін экранның төменгі 28%-ынан жоғары тұрады.
 */
export const Subtitles: React.FC<{ items: Subtitle[]; accent: string }> = ({ items, accent }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const t = frame / fps;
  const current = items.find((s) => t >= s.from && t < s.to);
  if (!current) return null;

  const pop = spring({ frame: frame - Math.round(current.from * fps), fps, config: { damping: 14 } });

  return (
    <AbsoluteFill style={{ justifyContent: "flex-end", alignItems: "center", paddingBottom: "28%" }}>
      <div
        style={{
          fontFamily,
          fontWeight: 800,
          fontSize: 72,
          lineHeight: 1.15,
          color: "white",
          textAlign: "center",
          maxWidth: 920,
          padding: "18px 32px",
          borderRadius: 24,
          background: "rgba(0,0,0,0.55)",
          borderBottom: `8px solid ${accent}`,
          transform: `scale(${0.85 + 0.15 * pop})`,
        }}
      >
        {current.text}
      </div>
    </AbsoluteFill>
  );
};
