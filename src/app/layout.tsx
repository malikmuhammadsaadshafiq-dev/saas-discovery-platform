import type { Metadata } from 'next';
import { Inter } from 'next/font/google';
import './globals.css';

const inter = Inter({ subsets: ['latin'] });

export const metadata: Metadata = {
  title: 'BuiltNow - Discover non-AI tools built by real developers',
  description: 'Find the best non-AI web, mobile, CLI, desktop, and API tools created by developers around the world.',
  keywords: 'developer tools, non-ai tools, web apps, mobile apps, cli tools, api tools',
};

export default function RootLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  return (
    <html lang="en">
      <body className={inter.className}>{children}</body>
    </html>
  );
}