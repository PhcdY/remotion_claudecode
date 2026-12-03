import React from "react";
import { interpolate, useCurrentFrame, useVideoConfig } from "remotion";
import { colors, fontText, shadow } from "./theme";

/**
 * Đếm ngược cho học sinh tự làm (beat TỰ LÀM, dòng có "tuLam" — skill viet-kich-ban › Tự làm thử).
 * Đặt ở góc sân khấu, KHÔNG che đề bài: đề và hình của bài tự làm phải còn nguyên trên màn hình suốt lúc đếm.
 * `from` = frame (trong beat) lúc lời của dòng có tuLam vừa dứt, tức E[i]; `seconds` = tuLam của dòng đó.
 */
export const TuLam: React.FC<{ from: number; seconds: number; x?: number; y?: number }> = ({
  from,
  seconds,
  x = 1560,
  y = 150,
}) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const end = from + seconds * fps;
  if (frame < from - 6 || frame > end + 12) return null;
  const o = interpolate(frame, [from - 6, from, end, end + 12], [0, 1, 1, 0], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });
  const left = Math.max(0, Math.ceil((end - frame) / fps));
  const frac = interpolate(frame, [from, end], [1, 0], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  const r = 64;
  const c = 2 * Math.PI * r;
  return (
    <div
      data-box="tu-lam"
      style={{
        position: "absolute",
        left: x,
        top: y,
        width: 270,
        padding: "20px 0 22px",
        borderRadius: 24,
        background: colors.panel,
        border: `3px solid ${colors.accent}`,
        boxShadow: shadow,
        opacity: o,
        display: "flex",
        flexDirection: "column",
        alignItems: "center",
        gap: 10,
        fontFamily: fontText,
        boxSizing: "border-box",
      }}
    >
      <svg width={2 * r + 16} height={2 * r + 16}>
        <circle cx={r + 8} cy={r + 8} r={r} fill="none" stroke={colors.panelBorder} strokeWidth={10} />
        <circle
          cx={r + 8}
          cy={r + 8}
          r={r}
          fill="none"
          stroke={colors.accent}
          strokeWidth={10}
          strokeLinecap="round"
          strokeDasharray={c}
          strokeDashoffset={c * (1 - frac)}
          transform={`rotate(-90 ${r + 8} ${r + 8})`}
        />
        <text
          x={r + 8}
          y={r + 8}
          textAnchor="middle"
          dominantBaseline="central"
          fill={colors.text}
          fontSize={56}
          fontWeight={700}
          fontFamily={fontText}
        >
          {left}
        </text>
      </svg>
      <div data-text="tu-lam" style={{ color: colors.accent, fontSize: 36, fontWeight: 700 }}>
        Tự làm thử
      </div>
    </div>
  );
};
