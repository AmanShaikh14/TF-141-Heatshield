import React from 'react';
import TeamMemberCard from './TeamMemberCard';
import { TEAM_SECTION, teamMembers } from './teamData';
import { cn } from '../../lib/utils';

/**
 * "The People Behind the Project" — reusable interactive team section.
 *
 * Single source of truth for member data (teamData.js) and card behaviour
 * (TeamMemberCard + HoverTransition). Establishes clear project leadership
 * hierarchy:
 *   - Featured Team Leader & Project Lead card on top (Bhavin Shankur)
 *   - Team TF-141 contributors balanced in an equal 2-column grid underneath
 *
 * Layout:
 *   - Lead tier: full-width featured profile card
 *   - Member tier: 1 column (mobile) → 2 columns (tablet & desktop)
 */
export default function TeamMemberCards({ className }) {
  const leadMember = teamMembers.find((member) => member.isLead) || teamMembers[0];
  const otherMembers = teamMembers.filter((member) => member.id !== leadMember?.id);

  return (
    <section className={cn('w-full px-4 py-12 sm:px-6 sm:py-16', className)}>
      <div className="mx-auto max-w-[1340px] space-y-10">
        {/* Section heading */}
        <div className="flex flex-col justify-between gap-4 md:flex-row md:items-end">
          <div className="space-y-1.5">
            <span className="block text-[11px] font-semibold uppercase tracking-wider text-[#0071e3] dark:text-[#2997ff]">
              {TEAM_SECTION.eyebrow}
            </span>
            <h2 className="text-[28px] font-semibold tracking-[-0.02em] text-[#1d1d1f] dark:text-[#f5f5f7] md:text-[34px]">
              {TEAM_SECTION.title}
            </h2>
          </div>
          <p className="max-w-lg text-[14px] leading-relaxed text-[#86868b] dark:text-[#a5a9b4]">
            {TEAM_SECTION.description}
          </p>
        </div>

        {/* Leadership Hierarchy */}
        <div className="space-y-6">
          {/* Featured Project Lead Tier */}
          {leadMember && (
            <div className="space-y-3">
              <div className="flex items-center gap-3">
                <span className="font-mono text-[10.5px] font-semibold uppercase tracking-[0.14em] text-[#0071e3] dark:text-[#2997ff]">
                  Project Lead
                </span>
                <span aria-hidden="true" className="h-px flex-1 bg-black/[0.06] dark:bg-white/[0.08]" />
              </div>
              <TeamMemberCard member={leadMember} featured />
            </div>
          )}

          {/* Core Team Members Tier */}
          {otherMembers.length > 0 && (
            <div className="space-y-3">
              <div className="flex items-center gap-3 pt-1">
                <span className="font-mono text-[10.5px] font-semibold uppercase tracking-[0.14em] text-[#86868b] dark:text-[#a5a9b4]">
                  Team TF-141 · Core Engineering &amp; Analytics
                </span>
                <span aria-hidden="true" className="h-px flex-1 bg-black/[0.06] dark:bg-white/[0.08]" />
              </div>
              <div className="grid grid-cols-1 items-stretch gap-6 md:grid-cols-2">
                {otherMembers.map((member) => (
                  <TeamMemberCard key={member.id} member={member} />
                ))}
              </div>
            </div>
          )}
        </div>
      </div>
    </section>
  );
}
