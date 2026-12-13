import { AbsoluteFill, Img, interpolate, staticFile, useCurrentFrame, useVideoConfig } from "remotion";

/** Бір сахна: сурет баяу үлкейеді (Ken Burns), басы мен соңы жұмсақ ауысады. */
export const Scene: React.FC<{ image?: string; index: number }> = ({ image, index }) => {
  const frame = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();
  const zoom = interpolate(frame, [0, durationInFrames], [1, 1.12]);
  const drift = interpolate(frame, [0, durationInFrames], [0, index % 2 === 0 ? -30 : 30]);
  const opacity = interpolate(frame, [0, 8, durationInFrames - 8, durationInFrames], [0, 1, 1, 0], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });

  if (!image) return null;

  return (
    <AbsoluteFill style={{ opacity }}>
      <Img
        src={staticFile(image)}
        style={{
          width: "100%",
          height: "100%",
          objectFit: "cover",
          transform: `scale(${zoom}) translateX(${drift}px)`,
        }}
      />
    </AbsoluteFill>
  );
};
