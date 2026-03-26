import type { Metadata } from "next";
import { JetBrains_Mono } from "next/font/google";
import "./globals.css";

const jetBrainsMono = JetBrains_Mono({
  variable: "--font-mono",
  subsets: ["latin"],
});

export const metadata: Metadata = {
  title: "CHESS",
  description: "Two-player chess client",
};

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  return (
    <html lang="en" className={`${jetBrainsMono.variable} h-full`}>
      <body className="min-h-full bg-black font-mono text-white">
        <div className="mx-auto w-full max-w-7xl px-4 py-4">
          <header className="mb-4 border-b border-white pb-3">
            <h1 className="text-xl uppercase tracking-widest">CHESS</h1>
          </header>
          {children}
        </div>
      </body>
    </html>
  );
}
