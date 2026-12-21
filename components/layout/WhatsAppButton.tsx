'use client';
import { usePathname } from 'next/navigation';
import site from '@/content/site.json';
import { waMessage } from '@/lib/waMessage';

// Floating WhatsApp button. The prefilled first message depends on the page (see lib/waMessage).

export default function WhatsAppButton() {
  const path = usePathname() || '/';
  const num = (site.whatsapp || '').replace(/\D/g, '');
  if (!num) return null;
  const href = `https://wa.me/${num}?text=${encodeURIComponent(waMessage(path))}`;
  return (
    <a className="wa-fab" href={href} target="_blank" rel="noopener" aria-label="Chat with RankEmpire on WhatsApp">
      <svg viewBox="0 0 32 32" aria-hidden="true" fill="currentColor">
        <path d="M16.04 3C9.06 3 3.4 8.63 3.4 15.57c0 2.22.59 4.39 1.7 6.3L3.3 28.7l7.03-1.84a12.7 12.7 0 0 0 5.7 1.36h.01c6.97 0 12.64-5.63 12.64-12.57C28.68 8.63 23.01 3 16.04 3Zm0 22.98h-.01a10.5 10.5 0 0 1-5.35-1.46l-.38-.23-4.17 1.09 1.11-4.05-.25-.41a10.36 10.36 0 0 1-1.6-5.53c0-5.78 4.72-10.47 10.65-10.47 5.78 0 10.45 4.7 10.45 10.47 0 5.78-4.71 10.59-10.45 10.59Zm5.74-7.84c-.31-.16-1.86-.91-2.15-1.02-.29-.1-.5-.16-.71.16-.21.31-.82 1.02-1 1.23-.18.21-.37.23-.68.08-.31-.16-1.33-.49-2.53-1.55-.94-.83-1.57-1.86-1.75-2.17-.18-.31-.02-.48.14-.63.14-.14.31-.37.47-.55.16-.18.21-.31.31-.52.1-.21.05-.39-.03-.55-.08-.16-.71-1.7-.97-2.33-.26-.61-.52-.53-.71-.54h-.6c-.21 0-.55.08-.84.39-.29.31-1.1 1.07-1.1 2.62 0 1.54 1.13 3.03 1.28 3.24.16.21 2.22 3.37 5.38 4.73.75.32 1.34.52 1.8.66.75.24 1.44.2 1.98.12.6-.09 1.86-.76 2.12-1.49.26-.73.26-1.36.18-1.49-.08-.13-.29-.21-.6-.36Z" />
      </svg>
      <span>Chat on WhatsApp</span>
    </a>
  );
}
