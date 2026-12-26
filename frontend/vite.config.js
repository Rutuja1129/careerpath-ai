// He file kay karta: JSX files madhe React import nahi, mhanun Vite la
// "automatic" JSX sangto — nahi tar "React is not defined" error yeto.
export default {
  esbuild: { jsx: "automatic" }
};
