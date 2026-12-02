import React from 'react';
import { Compass } from 'lucide-react';
import HoverTransition from './HoverTransition';
import { cn } from '../../lib/utils';

/**
 * Interactive team-member card built on the Componentry Hover Transition
 * design (wipe effect, bottom direction, Apple easing).
 *
 * Featured mode (Team Leader / Project Lead):
 *  - Slightly larger featured layout with restrained accent border & surface tint.
 *  - Displays TEAM LEADER label, PROJECT LEAD designation, role, PRN, and
 *    concise leadership summary directly in the default state.
 *  - Hover / tap / keyboard focus reveals detailed leadership & technical responsibilities.
 *
 * Standard member mode:
 *  - Displays name, technical role, and PRN in the default state so core info
 *    is always accessible without relying solely on hover.
 *  - Hover / tap / keyboard focus reveals individual project contributions.
 */
export default function TeamMemberCard({ member, featured = false }) {
  if (featured) {
    const leadDefaultView = (
      <div className="relative flex h-full min-w-0 flex-col justify-between gap-6 p-6 sm:p-7 md:p-9">
        <div className="grid grid-cols-1 gap-6 lg:grid-cols-12 lg:items-center">
          {/* Left: Identity, Leadership Indicators & Role */}
          <div className="min-w-0 space-y-3.5 lg:col-span-6">
            <div className="flex flex-wrap items-center gap-2">
              <span className="inline-flex items-center gap-1.5 rounded-[980px] bg-[#0071e3]/10 px-3 py-1 font-mono text-[11px] font-semibold uppercase tracking-[0.12em] text-[#0071e3] dark:bg-[#2997ff]/15 dark:text-[#2997ff]">
                <Compass size={12} aria-hidden="true" />
                <span>{member.badge || 'TEAM LEADER'}</span>
              </span>
              {member.secondaryBadge && (
                <span className="inline-flex items-center rounded-[980px] border border-black/[0.08] bg-white/80 px-3 py-1 font-mono text-[11px] font-medium uppercase tracking-[0.1em] text-[#1d1d1f] dark:border-white/[0.1] dark:bg-[#22252b] dark:text-[#f5f5f7]">
                  {member.secondaryBadge}
                </span>
              )}
            </div>

            <div className="space-y-1.5">
              <h3 className="break-words text-[22px] font-semibold uppercase tracking-[-0.015em] text-[#1d1d1f] dark:text-[#f5f5f7] sm:text-[24px] md:text-[28px]">
                {member.name}
              </h3>
              <p className="team-member-role-pill inline-flex w-fit max-w-full rounded-[980px] bg-[#0071e3]/[0.07] px-3 py-1 text-[13.5px] font-semibold text-[#0071e3] dark:bg-[#2997ff]/12 dark:text-[#58a6ff] sm:text-[14.5px]">
                {member.role}
              </p>
            </div>

            <div className="pt-0.5">
              <span className="inline-flex w-fit rounded-[980px] border border-black/[0.05] bg-[#f5f5f7] px-3.5 py-1 font-mono text-[11.5px] font-medium text-[#1d1d1f] dark:border-white/[0.06] dark:bg-[#22252b] dark:text-[#f5f5f7]">
                PRN: {member.prn}
              </span>
            </div>
          </div>

          {/* Right: Concise Leadership Summary */}
          <div className="min-w-0 flex flex-col justify-between gap-4 border-t border-black/[0.06] pt-5 dark:border-white/[0.08] lg:col-span-6 lg:border-l lg:border-t-0 lg:pl-8 lg:pt-0">
            <div>
              <span className="text-[10.5px] font-semibold uppercase tracking-[0.14em] text-[#0071e3] dark:text-[#2997ff]">
                Project Architecture &amp; Leadership
              </span>
              <p className="mt-2.5 text-[14px] leading-relaxed text-[#6e6e73] dark:text-[#a5a9b4]">
                {member.summary}
              </p>
            </div>
            <p className="text-[10px] font-medium uppercase tracking-[0.14em] text-[#86868b] dark:text-[#7a7f8d]">
              Hover or tap — view leadership &amp; technical responsibilities
            </p>
          </div>
        </div>
      </div>
    );

    const leadHoverView = (
      <div className="flex h-full min-w-0 flex-col justify-between gap-5 p-6 sm:p-7 md:p-9">
        <div className="flex flex-col justify-between gap-3 border-b border-black/[0.06] pb-4 dark:border-white/[0.08] sm:flex-row sm:items-center">
          <div>
            <div className="flex flex-wrap items-center gap-2">
              <span className="inline-flex items-center gap-1.5 rounded-[980px] bg-[#0071e3]/10 px-2.5 py-0.5 font-mono text-[10px] font-semibold uppercase tracking-[0.12em] text-[#0071e3] dark:bg-[#2997ff]/15 dark:text-[#2997ff]">
                <Compass size={11} aria-hidden="true" />
                <span>{member.badge || 'TEAM LEADER'}</span>
              </span>
              <span className="font-mono text-[11px] font-medium text-[#86868b] dark:text-[#a5a9b4]">
                PRN: {member.prn}
              </span>
            </div>
            <h3 className="mt-2 text-[22px] font-semibold uppercase tracking-[-0.015em] text-[#1d1d1f] dark:text-[#f5f5f7]">
              {member.name}
            </h3>
          </div>
          <div className="text-left sm:text-right">
            <span className="text-[10px] font-semibold uppercase tracking-[0.14em] text-[color:var(--accent)]">
              Role
            </span>
            <p className="mt-0.5 text-[14px] font-medium text-[#1d1d1f] dark:text-[#f5f5f7]">
              {member.role}
            </p>
          </div>
        </div>

        <div>
          <span className="text-[10px] font-semibold uppercase tracking-[0.14em] text-[#86868b] dark:text-[#7a7f8d]">
            Leadership &amp; Technical Responsibilities
          </span>
          <ul className="mt-3 grid grid-cols-1 gap-x-8 gap-y-2.5 md:grid-cols-2">
            {member.contributions.map((contribution) => (
              <li key={contribution} className="flex gap-2.5">
                <span
                  aria-hidden="true"
                  className="mt-[8px] h-px w-2.5 shrink-0 rounded-full bg-[color:var(--accent)]"
                />
                <span className="text-[13px] leading-relaxed text-[#6e6e73] dark:text-[#a5a9b4]">
                  {contribution}
                </span>
              </li>
            ))}
          </ul>
        </div>
      </div>
    );

    return (
      <HoverTransition
        effect="wipe"
        direction="bottom"
        duration={0.6}
        maxTilt={1.6}
        glare
        aria-label={`${member.name} — ${member.position}, ${member.technicalRole}. Activate to view leadership and technical responsibilities.`}
        overlayClassName="rounded-[28px] bg-white dark:bg-[#191b20]"
        className={cn(
          'team-member-card team-member-card--featured h-full overflow-hidden rounded-[28px] border border-[#0071e3]/25 dark:border-[#2997ff]/30',
          'bg-gradient-to-b from-white to-[#f6f9ff] shadow-[0_4px_24px_rgba(0,113,227,0.06)]',
          'dark:from-[#191b20] dark:to-[#151923] dark:shadow-[0_4px_24px_rgba(0,0,0,0.35)]',
          '[--accent:var(--accent-l)] dark:[--accent:var(--accent-d)]',
          'focus-visible:ring-2 focus-visible:ring-[#0071e3] focus-visible:ring-offset-2 focus-visible:ring-offset-[#fafafc]',
          'dark:focus-visible:ring-[#2997ff] dark:focus-visible:ring-offset-[#101114]'
        )}
        style={{
          '--accent-l': member.accentLight,
          '--accent-d': member.accentDark,
        }}
        defaultComponent={leadDefaultView}
        hoverComponent={leadHoverView}
      />
    );
  }

  const defaultView = (
    <div className="relative flex h-full min-w-0 flex-col items-center justify-between p-6 text-center sm:p-8">
      <div aria-hidden="true" className="hidden sm:block" />
      <div className="flex flex-col items-center">
        <h3 className="break-words text-[20px] font-semibold uppercase tracking-tight text-[#1d1d1f] dark:text-[#f5f5f7] sm:text-[22px]">
          {member.name}
        </h3>
        <span className="team-member-role-pill mt-3 inline-flex w-fit rounded-[980px] bg-[color:var(--accent)]/12 px-3.5 py-1 text-[12.5px] font-semibold text-[color:var(--accent)]">
          {member.role}
        </span>
        <span className="mt-3 inline-flex w-fit rounded-[980px] border border-black/[0.05] bg-[#f5f5f7] px-4 py-1.5 font-mono text-[12px] font-medium text-[#1d1d1f] dark:border-white/[0.06] dark:bg-[#22252b] dark:text-[#f5f5f7]">
          PRN: {member.prn}
        </span>
      </div>
      <p className="pt-6 text-center text-[10px] font-medium uppercase tracking-[0.14em] text-[#86868b] dark:text-[#7a7f8d]">
        Hover or tap — view contributions
      </p>
    </div>
  );

  const hoverView = (
    <div className="flex h-full min-w-0 flex-col p-6 sm:p-8">
      <h3 className="break-words text-[19px] font-semibold uppercase tracking-tight text-[#1d1d1f] dark:text-[#f5f5f7] sm:text-[20px]">
        {member.name}
      </h3>
      <span className="mt-2.5 inline-flex w-fit rounded-[980px] border border-black/[0.05] bg-[#f5f5f7] px-3 py-1 font-mono text-[11px] font-medium text-[#1d1d1f] dark:border-white/[0.06] dark:bg-[#22252b] dark:text-[#f5f5f7]">
        PRN: {member.prn}
      </span>

      <div className="mt-5 border-t border-black/[0.05] pt-4 dark:border-white/[0.07]">
        <span className="text-[10.5px] font-semibold uppercase tracking-[0.14em] text-[color:var(--accent)]">
          Role
        </span>
        <p className="mt-1.5 text-[15px] font-semibold leading-snug text-[#1d1d1f] dark:text-[#f5f5f7]">
          {member.role}
        </p>
      </div>

      <div className="mt-5">
        <span className="text-[10.5px] font-semibold uppercase tracking-[0.14em] text-[#86868b] dark:text-[#7a7f8d]">
          Work
        </span>
        <ul className="mt-3 space-y-2.5">
          {member.contributions.map((contribution) => (
            <li key={contribution} className="flex gap-2.5">
              <span
                aria-hidden="true"
                className="mt-[8px] h-px w-2.5 shrink-0 rounded-full bg-[color:var(--accent)]"
              />
              <span className="text-[13px] leading-relaxed text-[#6e6e73] dark:text-[#a5a9b4]">
                {contribution}
              </span>
            </li>
          ))}
        </ul>
      </div>
    </div>
  );

  return (
    <HoverTransition
      effect="wipe"
      direction="bottom"
      duration={0.6}
      maxTilt={2.4}
      glare
      aria-label={`${member.name} — ${member.role}. Activate to view contributions.`}
      overlayClassName="rounded-[28px] bg-white dark:bg-[#191b20]"
      className={cn(
        'team-member-card h-full min-h-[280px] sm:min-h-[290px] overflow-hidden rounded-[28px] border border-black/[0.06] dark:border-white/[0.08]',
        'bg-white shadow-[0_2px_16px_rgba(0,0,0,0.04)] dark:bg-[#191b20] dark:shadow-[0_2px_16px_rgba(0,0,0,0.3)]',
        '[--accent:var(--accent-l)] dark:[--accent:var(--accent-d)]',
        'focus-visible:ring-2 focus-visible:ring-[#0071e3] focus-visible:ring-offset-2 focus-visible:ring-offset-[#fafafc]',
        'dark:focus-visible:ring-[#2997ff] dark:focus-visible:ring-offset-[#101114]'
      )}
      style={{
        '--accent-l': member.accentLight,
        '--accent-d': member.accentDark,
      }}
      defaultComponent={defaultView}
      hoverComponent={hoverView}
    />
  );
}
