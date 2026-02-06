import { useCurrentFrame, useVideoConfig, interpolate } from "remotion";

export const HelloWorld: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();

  // Fade in animation
  const opacity = interpolate(
    frame,
    [0, 2 * fps],
    [0, 1],
    { extrapolateRight: "clamp" }
  );

  // Slide in from left
  const translateX = interpolate(
    frame,
    [0, 2 * fps],
    [-100, 0],
    { extrapolateRight: "clamp" }
  );

  // Scale animation
  const scale = interpolate(
    frame,
    [0, 1 * fps],
    [0.5, 1],
    { extrapolateRight: "clamp" }
  );

  return (
    <div
      style={{
        flex: 1,
        display: "flex",
        flexDirection: "column",
        justifyContent: "center",
        alignItems: "center",
        backgroundColor: "#1a1a2e",
        opacity,
        transform: `translateX(${translateX}px) scale(${scale})`,
      }}
    >
      <h1
        style={{
          fontSize: 120,
          fontWeight: "bold",
          color: "#e94560",
          marginBottom: 20,
        }}
      >
        Hello World!
      </h1>
      <p
        style={{
          fontSize: 48,
          color: "#ffffff",
        }}
      >
        Remotion + Claude Skills
      </p>
      <p
        style={{
          fontSize: 24,
          color: "#a0a0a0",
          marginTop: 20,
        }}
      >
        Frame: {frame} / {durationInFrames}
      </p>
    </div>
  );
};
