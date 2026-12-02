import React from 'react';
import { Link } from 'react-router-dom';
import IndianFlag from '../branding/IndianFlag';
import { useAuth } from '../../context/AuthContext';
import ThemeToggle from '../common/ThemeToggle';
import { MagneticNav, MagneticNavLink } from './MagneticNav';

const NAV_LINKS = [
  { path: '/', label: 'Overview' },
  { path: '/dashboard', label: 'Dashboard' },
  { path: '/heat-map', label: 'Heat Map' },
  { path: '/explore-data', label: 'Explore Data' },
  { path: '/methodology', label: 'Methodology' },
  { path: '/system-architecture', label: 'Architecture' },
  { path: '/team', label: 'Team & Project' },
];

export default function Navbar({ onOpenMobileMenu, isMobileMenuOpen = false }) {
  const { user, profile } = useAuth();

  return (
    <header className="fixed top-0 left-0 right-0 z-50 bg-white/80 dark:bg-[#101114]/85 backdrop-blur-xl border-b border-black/[0.06] dark:border-white/[0.08] transition-colors duration-200">
      <div className="h-[52px] w-full max-w-[1440px] mx-auto px-3 sm:px-6 lg:px-8 flex items-center justify-between gap-2 sm:gap-4">
        {/* Left: Brand Emblem & Minimal Title */}
        <Link
          to="/"
          className="navbar-control-focus flex items-center gap-2.5 rounded-lg py-1 pr-1 group shrink-0"
          aria-label="HeatShield Home"
        >
          <img
            alt="HeatShield Emblem"
            className="h-6 sm:h-7 w-auto object-contain transition-transform group-hover:scale-105 shrink-0"
            src="/branding/heatshield-icon.svg"
          />
          <div className="flex items-baseline gap-2">
            <span className="font-semibold text-[15px] sm:text-[16px] text-[#1d1d1f] dark:text-[#f5f5f7] tracking-tight transition-colors">
              HeatShield
            </span>
            <span className="hidden sm:inline-block text-[11px] text-[#86868b] dark:text-[#a5a9b4] font-medium tracking-normal transition-colors">
              Solapur TF-141
            </span>
          </div>
        </Link>

        {/* Center: Apple-style Minimal Navigation (magnetic interaction) */}
        <MagneticNav
          className="hidden xl:flex items-center gap-1.5 2xl:gap-2.5 h-full shrink-0"
          aria-label="Main Navigation"
        >
          {NAV_LINKS.map((item) => (
            <MagneticNavLink
              key={item.path}
              to={item.path}
              end={item.path === '/'}
              className={({ isActive }) =>
                `navbar-link ${isActive ? 'navbar-link--active' : ''}`
              }
            >
              {item.label}
            </MagneticNavLink>
          ))}
        </MagneticNav>

        {/* Right: Academic Simulation Pill, Flag, Action Button, Theme Toggle & Avatar */}
        <div className="flex items-center gap-1.5 sm:gap-2.5 shrink-0">
          {/* Academic Simulation Pill */}
          <div className="hidden lg:inline-flex items-center gap-1.5 px-2.5 py-1 rounded-full bg-black/[0.03] dark:bg-white/[0.06] border border-black/[0.04] dark:border-white/[0.08] text-[#6e6e73] dark:text-[#a5a9b4] shrink-0 select-none transition-colors">
            <span className="w-1.5 h-1.5 rounded-full bg-[#059669] shrink-0"></span>
            <span className="font-mono text-[10px] uppercase tracking-wider font-medium">
              Simulation 2021–2025
            </span>
          </div>

          {/* Indian Identity Pill */}
          <div
            className="hidden 2xl:inline-flex items-center gap-1.5 px-2 py-1 rounded-full bg-black/[0.02] dark:bg-white/[0.04] border border-black/[0.04] dark:border-white/[0.08] text-[11px] text-[#6e6e73] dark:text-[#a5a9b4] cursor-default shrink-0 select-none transition-colors"
            title="Made For Indians - Made By Indians"
          >
            <IndianFlag size="xs" />
            <span className="font-medium text-[11px]">Solapur, MH</span>
          </div>

          {/* Theme Toggle Button */}
          <ThemeToggle variant="icon" />

          {/* Submit Reading CTA (Apple Pill Style) */}
          <Link
            to="/submit-reading"
            className="navbar-control-focus inline-flex items-center justify-center px-3 sm:px-3.5 h-[32px] rounded-full bg-[#0071e3] hover:bg-[#0077ed] active:scale-[0.98] text-white font-medium text-[12px] sm:text-[13px] transition-all shadow-sm hover:shadow-[0_4px_12px_rgba(0,113,227,0.28)] shrink-0 whitespace-nowrap"
          >
            Submit Reading
          </Link>

          {/* User Profile Avatar */}
          <Link
            to={user ? "/profile" : "/login"}
            className="navbar-control-focus w-[32px] h-[32px] rounded-full bg-[#f5f5f7] dark:bg-[#22252b] hover:bg-[#e8e8ed] dark:hover:bg-[#2e323b] text-[#1d1d1f] dark:text-[#f5f5f7] border border-black/[0.08] dark:border-white/[0.1] flex items-center justify-center transition-all shrink-0 hover:ring-2 hover:ring-[#0071e3]/30"
            title={user ? `Profile: ${profile?.full_name || user.email}` : "Sign In to HeatShield"}
            aria-label="User Account"
          >
            {user && profile?.full_name ? (
              <span className="text-[12px] font-semibold text-[#1d1d1f] dark:text-[#f5f5f7]">
                {profile.full_name.charAt(0).toUpperCase()}
              </span>
            ) : (
              <span className="material-symbols-outlined text-[18px] text-[#6e6e73] dark:text-[#a5a9b4]" aria-hidden="true">person</span>
            )}
          </Link>

          {/* Mobile Hamburger Trigger */}
          <button
            type="button"
            onClick={onOpenMobileMenu}
            className="navbar-control-focus xl:hidden w-9 h-9 rounded-full bg-[#f5f5f7] dark:bg-[#22252b] border border-black/[0.08] dark:border-white/[0.1] text-[#1d1d1f] dark:text-[#f5f5f7] hover:bg-[#e8e8ed] dark:hover:bg-[#2e323b] active:scale-95 transition-all shrink-0 flex items-center justify-center"
            aria-label="Open Navigation Menu"
            aria-expanded={isMobileMenuOpen}
            aria-controls="mobile-navigation-drawer"
          >
            <span className="material-symbols-outlined text-[20px]" aria-hidden="true">menu</span>
          </button>
        </div>
      </div>
    </header>
  );
}
