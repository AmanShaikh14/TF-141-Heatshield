import React, { useEffect, useMemo, useRef, useState } from 'react';
import { motion, useMotionValue, useSpring, useTransform } from 'framer-motion';
import { cn } from '../../lib/utils';
import { usePrefersReducedMotion } from '../team/usePrefersReducedMotion';

/**
 * TextRepel — JSX adaptation of `@componentry/text-repel`
 * (shadcn registry component powered by `framer-motion`).
 *
 * Preserves the full `@componentry/text-repel` prop API (`text`, `className`,
 * `letterClassName`, `radius`, `strength`, `mode`, `stiffness`, `damping`,
 * `mass`) while adapting it for production accessibility and responsiveness:
 *  - Automatically disables per-letter pointer physics on coarse/touch pointers
 *    (`(hover: hover) and (pointer: fine)` false) and when
 *    `prefers-reduced-motion: reduce` is active, rendering crisp native text.
 *  - Exposes one clean accessible text node via `.sr-only` while marking
 *    visual glyph spans `aria-hidden="true"` so screen readers read words once.
 *  - Groups letters per word inside `whitespace-nowrap` wrappers so responsive
 *    line breaks never split a word in half.
 *  - Re-captures glyph origins after webfont loading and container resizes.
 */

function useFineHoverCapable() {
  const [capable, setCapable] = useState(false);

  useEffect(() => {
    if (typeof window === 'undefined' || typeof window.matchMedia !== 'function') {
      return undefined;
    }

    const mq = window.matchMedia('(hover: hover) and (pointer: fine)');
    const update = () => setCapable(mq.matches);
    update();

    if (mq.addEventListener) {
      mq.addEventListener('change', update);
      return () => mq.removeEventListener('change', update);
    }

    // Legacy Safari fallback
    mq.addListener(update);
    return () => mq.removeListener(update);
  }, []);

  return capable;
}

function RepelLetter({
  letter,
  mouseX,
  mouseY,
  radius,
  strength,
  mode,
  stiffness,
  damping,
  mass,
  className,
}) {
  const ref = useRef(null);
  const originX = useRef(0);
  const originY = useRef(0);

  const x = useMotionValue(0);
  const y = useMotionValue(0);
  const springX = useSpring(x, { stiffness, damping, mass });
  const springY = useSpring(y, { stiffness, damping, mass });

  // Subtle tilt proportional to horizontal displacement
  const rotate = useTransform(springX, (v) => v * 0.3);

  // Capture original position relative to the `[data-text-repel]` container
  useEffect(() => {
    let active = true;
    const capture = () => {
      if (!active || !ref.current) return;
      const container = ref.current.closest('[data-text-repel]');
      if (!container) return;
      const cr = container.getBoundingClientRect();
      const lr = ref.current.getBoundingClientRect();
      originX.current = lr.left - springX.get() - cr.left + lr.width / 2;
      originY.current = lr.top - springY.get() - cr.top + lr.height / 2;
    };

    const raf = requestAnimationFrame(capture);
    window.addEventListener('resize', capture);

    if (typeof document !== 'undefined' && document.fonts?.ready) {
      document.fonts.ready.then(capture).catch(() => {});
    }

    let ro = null;
    const containerEl = ref.current?.closest('[data-text-repel]');
    if (containerEl && typeof ResizeObserver !== 'undefined') {
      ro = new ResizeObserver(capture);
      ro.observe(containerEl);
    }

    return () => {
      active = false;
      cancelAnimationFrame(raf);
      window.removeEventListener('resize', capture);
      if (ro) ro.disconnect();
    };
  }, [springX, springY]);

  // React to cursor position changes via motion value subscriptions
  useEffect(() => {
    const update = () => {
      const mx = mouseX.get();
      const my = mouseY.get();
      const dx = originX.current - mx;
      const dy = originY.current - my;
      const distance = Math.sqrt(dx * dx + dy * dy);

      if (distance < radius && distance > 0) {
        // Quadratic falloff for natural-feeling force
        const force = ((1 - distance / radius) ** 2) * strength;
        const angle = Math.atan2(dy, dx);
        const dir = mode === 'attract' ? -1 : 1;
        x.set(Math.cos(angle) * force * dir);
        y.set(Math.sin(angle) * force * dir);
      } else {
        x.set(0);
        y.set(0);
      }
    };

    const unsubX = mouseX.on('change', update);
    const unsubY = mouseY.on('change', update);
    return () => {
      unsubX();
      unsubY();
    };
  }, [mouseX, mouseY, radius, strength, mode, x, y]);

  if (letter === ' ') {
    return (
      <span className="inline-block whitespace-pre" aria-hidden="true">
        {' '}
      </span>
    );
  }

  return (
    <motion.span
      ref={ref}
      className={cn(
        'inline-block whitespace-pre will-change-transform',
        className
      )}
      style={{ x: springX, y: springY, rotate }}
      aria-hidden="true"
    >
      {letter}
    </motion.span>
  );
}

export function TextRepel({
  text,
  className,
  letterClassName,
  radius = 120,
  strength = 45,
  mode = 'repel',
  stiffness = 180,
  damping = 14,
  mass = 0.4,
  disabled = false,
}) {
  const containerRef = useRef(null);
  const mouseX = useMotionValue(-9999);
  const mouseY = useMotionValue(-9999);

  const reducedMotion = usePrefersReducedMotion();
  const fineHover = useFineHoverCapable();
  const isInteractive = !disabled && fineHover && !reducedMotion;

  const tokens = useMemo(() => String(text ?? '').split(/(\s+)/), [text]);

  if (!isInteractive) {
    return (
      <span data-text-repel-static="" className={cn('inline', className)}>
        {text}
      </span>
    );
  }

  return (
    <span
      ref={containerRef}
      data-text-repel=""
      className={cn(
        'inline-flex flex-wrap items-baseline select-none',
        className
      )}
      onMouseMove={(e) => {
        const rect = containerRef.current?.getBoundingClientRect();
        if (!rect) return;
        mouseX.set(e.clientX - rect.left);
        mouseY.set(e.clientY - rect.top);
      }}
      onMouseLeave={() => {
        mouseX.set(-9999);
        mouseY.set(-9999);
      }}
    >
      <span className="sr-only">{text}</span>
      {tokens.map((token, tokenIndex) => {
        if (!token) return null;

        if (/^\s+$/.test(token)) {
          return (
            <span
              key={`space-${tokenIndex}`}
              className="inline-block whitespace-pre"
              aria-hidden="true"
            >
              {token}
            </span>
          );
        }

        return (
          <span
            key={`word-${tokenIndex}`}
            className="inline-flex whitespace-nowrap"
            aria-hidden="true"
          >
            {Array.from(token).map((letter, charIndex) => (
              <RepelLetter
                key={`${tokenIndex}-${charIndex}`}
                letter={letter}
                mouseX={mouseX}
                mouseY={mouseY}
                radius={radius}
                strength={strength}
                mode={mode}
                stiffness={stiffness}
                damping={damping}
                mass={mass}
                className={letterClassName}
              />
            ))}
          </span>
        );
      })}
    </span>
  );
}

export default TextRepel;
