import type { ReactNode } from 'react';
import { SafetyNotice } from './SafetyNotice';

type LayoutProps = {
  children: ReactNode;
};

export function Layout({ children }: LayoutProps) {
  return (
    <div className="app-shell">
      <header className="app-header">
        <div>
          <p className="eyebrow">Backend-connected web prototype</p>
          <h1>Matritto</h1>
          <p className="lede">Trusted pregnancy guidance, practical next steps, and appointment preparation.</p>
        </div>
        <SafetyNotice />
      </header>
      <main>{children}</main>
    </div>
  );
}
