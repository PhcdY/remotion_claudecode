import React from "react";
import { interpolate, useCurrentFrame, useVideoConfig } from "remotion";
import { colors, fontText, shadow } from "./theme";

/** Section nào được hiện cho người xem (skill dung-video › Bước 2). */
export const VISIBLE_SECTIONS = ["TRONG ĐỀ THI", "BẪY THƯỜNG GẶP", "GIẢI ĐÁP"];

/** Số giây thẻ mở beat chiếm (hình chính vào sau mốc này). */
export const SECTION_CARD_SECONDS = 1.2;
/** Thẻ đề mục của video bài giảng dài hơn để kịp đọc "II. Hình thành kiến thức". */
export const LECTURE_CARD_SECONDS = 1.6;

/**
 * Khung bài giảng (skill viet-kich-ban › Khung bài giảng): section → tên đề mục hiện cho người xem.
 * Đề mục lớn được đánh số La Mã theo thứ tự xuất hiện, như mục lục của một tiết học.
 */
export const LECTURE_HEADINGS: Record<string, string> = {
  "KHỞI ĐỘNG": "Khởi động",
  "KIẾN THỨC": "Hình thành kiến thức",
  "MINH HOẠ": "Minh hoạ",
  "THỰC TẾ": "Liên hệ thực tế",
  "KIỂM TRA NHANH": "Kiểm tra nhanh",
  "NHẮC LẠI": "Nhắc lại kiến thức",
  "DẠNG BÀI": "Dạng",
  "TỔNG KẾT": "Tổng kết",
};
/** Đề mục nhỏ bên trong một phần: không đánh số. */
export const LECTURE_SUBHEADINGS: Record<string, string> = {
  "VÍ DỤ MẪU": "Ví dụ mẫu",
  "TỰ LÀM": "Tự làm thử",
  "LƯU Ý": "Lưu ý",
};
const ROMAN = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI", "XII"];

/**
 * Chữ trên thẻ mở beat cho từng beat ("" = không thẻ).
 * - Video bài giảng (`lecture`): beat đầu của mỗi phần có thẻ "II. Hình thành kiến thức"; DẠNG BÀI → "III. Dạng 1 · <tieuDe>";
 *   VÍ DỤ MẪU / TỰ LÀM / LƯU Ý có thẻ nhỏ không số. `tieuDe` của beat thay tên mặc định.
 * - Mọi video: TRONG ĐỀ THI, BẪY THƯỜNG GẶP, GIẢI ĐÁP giữ thẻ như cũ.
 */
export const sectionCardLabels = (beats: { section: string; tieuDe?: string }[], lecture: boolean): string[] => {
  let part = 0;
  let dang = 0;
  return beats.map((b, i) => {
    const s = b.section;
    const prev = i > 0 ? beats[i - 1].section : undefined;
    if (lecture && LECTURE_HEADINGS[s] !== undefined) {
      if (s === prev) return "";
      part += 1;
      const num = ROMAN[part - 1] ?? String(part);
      if (s === "DẠNG BÀI") {
        dang += 1;
        return `${num}. Dạng ${dang}${b.tieuDe ? ` · ${b.tieuDe}` : ""}`;
      }
      return `${num}. ${b.tieuDe ?? LECTURE_HEADINGS[s]}`;
    }
    if (lecture && LECTURE_SUBHEADINGS[s] !== undefined) {
      return s === prev ? "" : (b.tieuDe ?? LECTURE_SUBHEADINGS[s]);
    }
    return VISIBLE_SECTIONS.indexOf(s) >= 0 ? s : "";
  });
};

/** Số giây thẻ của một nhãn (thẻ đề thi giữ 1,2 s; đề mục bài giảng 1,6 s). */
export const cardSeconds = (label: string) =>
  !label ? 0 : VISIBLE_SECTIONS.indexOf(label) >= 0 ? SECTION_CARD_SECONDS : LECTURE_CARD_SECONDS;

// Thẻ mở beat: chữ to giữa vùng hình, ~1,2 giây rồi biến mất.
export const SectionCard: React.FC<{ label: string }> = ({ label }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const end = cardSeconds(label) * fps;
  // đề mục bài giảng: chữ thường, không giãn chữ, tự xuống dòng nếu tên dài
  const lecture = VISIBLE_SECTIONS.indexOf(label) < 0;
  const o = interpolate(frame, [0, 6, end - 8, end], [0, 1, 1, 0], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });
  const isTrap = label === "BẪY THƯỜNG GẶP" || label === "Lưu ý";
  return (
    <div
      style={{
        position: "absolute",
        left: 0,
        right: 0,
        top: 330,
        display: "flex",
        justifyContent: "center",
        opacity: o,
        scale: interpolate(frame, [0, 10], [0.9, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" }),
      }}
    >
      <div
        data-text="section"
        style={{
          padding: "28px 64px",
          borderRadius: 28,
          border: `4px solid ${isTrap ? colors.warn : colors.accent}`,
          color: isTrap ? colors.warn : colors.accent,
          background: colors.panel,
          boxShadow: shadow,
          fontFamily: fontText,
          fontWeight: 700,
          fontSize: lecture ? 68 : 84,
          letterSpacing: lecture ? 0 : 6,
          maxWidth: 1500,
          textAlign: "center",
        }}
      >
        {label}
      </div>
    </div>
  );
};
