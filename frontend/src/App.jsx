import SystemStatus from "./SystemStatus.jsx";

export default function App() {
  return (
    <>
      <header>
        <h1>Never Go Broker</h1>
        <p>Buy and sell apartments directly, with no agent in between.</p>
      </header>
      <main>
        <SystemStatus />
      </main>
    </>
  );
}
