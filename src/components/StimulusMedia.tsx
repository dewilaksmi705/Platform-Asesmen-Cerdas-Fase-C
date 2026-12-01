import type { StimulusGambar, StimulusTabel } from '../types/assessment';

/**
 * Membersihkan SVG stimulus sebelum ditampilkan. SVG bank soal dibuat oleh
 * server, tetapi tetap disaring: tanpa <script>, <foreignObject>, atribut on*,
 * maupun tautan javascript:.
 */
export function sanitizeSvg(svg: string): string {
  if (!svg || !svg.trim().startsWith('<svg')) return '';
  return svg
    .replace(/<script[\s\S]*?<\/script>/gi, '')
    .replace(/<foreignObject[\s\S]*?<\/foreignObject>/gi, '')
    .replace(/\son[a-z]+\s*=\s*"[^"]*"/gi, '')
    .replace(/\son[a-z]+\s*=\s*'[^']*'/gi, '')
    .replace(/(href|xlink:href)\s*=\s*"\s*javascript:[^"]*"/gi, '');
}

interface StimulusMediaProps {
  stimulus?: string;
  tabel?: StimulusTabel;
  gambar?: StimulusGambar;
  compact?: boolean;
}

export function StimulusMedia({ stimulus, tabel, gambar, compact = false }: StimulusMediaProps) {
  if (!stimulus && !tabel && !gambar) return null;
  const cleanSvg = gambar ? sanitizeSvg(gambar.svg) : '';
  return (
    <div
      className={`bg-slate-50 border border-slate-200/90 rounded-xl ${
        compact ? 'p-3 text-sm' : 'p-4 sm:p-5 text-sm sm:text-[15px]'
      } text-slate-800 leading-relaxed space-y-3 break-inside-avoid`}
    >
      {stimulus && <p className="whitespace-pre-line">{stimulus}</p>}

      {tabel && tabel.header.length > 0 && (
        <div className="overflow-x-auto">
          <table className="min-w-[240px] border-collapse bg-white text-sm">
            {tabel.judul && (
              <caption className="text-left font-semibold text-navy-900 pb-1">{tabel.judul}</caption>
            )}
            <thead>
              <tr>
                {tabel.header.map((h, i) => (
                  <th key={i} className="border border-slate-300 bg-sky-50 px-3 py-1.5 text-left font-semibold text-navy-900">
                    {h}
                  </th>
                ))}
              </tr>
            </thead>
            <tbody>
              {tabel.rows.map((row, r) => (
                <tr key={r}>
                  {row.map((cell, c) => (
                    <td key={c} className="border border-slate-300 px-3 py-1.5 tabular-nums">
                      {cell}
                    </td>
                  ))}
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}

      {cleanSvg && (
        <figure className="bg-white rounded-lg border border-slate-200 p-2 flex justify-center">
          <div
            className="w-full max-w-[460px] [&_svg]:w-full [&_svg]:h-auto"
            role="img"
            aria-label={gambar?.alt ?? 'Gambar stimulus'}
            // SVG berasal dari bank soal server dan sudah disaring oleh sanitizeSvg.
            dangerouslySetInnerHTML={{ __html: cleanSvg }}
          />
        </figure>
      )}
    </div>
  );
}

export const LEVEL_BADGE: Record<string, string> = {
  Pemahaman: 'bg-sky-50 text-sky-700 border-sky-200',
  Aplikasi: 'bg-amber-50 text-amber-700 border-amber-200',
  Penalaran: 'bg-rose-50 text-rose-700 border-rose-200',
};
