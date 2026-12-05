import "./globals.css";

export const metadata = {
  title: "MedVision AI | Research workspace",
  description: "An educational research workspace for chest X-ray machine learning and explainability."
};

export default function RootLayout({ children }) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  );
}
