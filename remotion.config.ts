import { defineConfig } from "@remotion/cli/config";

export default defineConfig({
  // Set the codec for rendering videos
  codec: "h264",

  // Set the output location for rendered videos
  outputLocation: "out/{composition}.{codec}",

  // Enable image format for still frames
  imageFormat: "jpeg",

  // Set the number of concurrent renders
  concurrency: 4,

  // Set the pixel format for video output
  pixelFormat: "yuv420p",

  // Enable verbose logging
  logLevel: "info",
});
