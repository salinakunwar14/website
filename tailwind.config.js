/** @type {import('tailwindcss').Config} */
module.exports = {
  content: ['./templates/**/*.html'],
  theme: {
    extend: {
      colors: {
        // Logo theme: blue leads, leaf green supports it.
        ink: '#0F2233',
        brand: '#0071B3',
        'brand-deep': '#0B3A63',
        'brand-dark': '#092C4D',
        leaf: '#69B345',
        'leaf-dark': '#4F8A33',
        lime: '#BDE58A',
        paper: '#FFFFFF',
        mist: '#E3F0FA',
        warm: '#F4B400',
        coral: '#E87A5D',
        teal: '#0D9488',
        accent: '#0071B3',
        body: '#3D5060',
        muted: '#516476',
        line: '#D3DEE8',
        'on-brand': {
          DEFAULT: '#E8F2FB',
          soft: '#C6DAEC',
          mute: '#A9C2D8',
        },
        danger: '#B42318',
        'danger-bg': '#FDF1F0',
        'danger-line': '#F0B4AE',
        success: '#9ED18B',
      },
      fontFamily: {
        // One family for the whole site. Numbers use DM Mono for the slashed zero.
        heading: ['"DM Sans"', 'system-ui', 'sans-serif'],
        body: ['"DM Sans"', 'system-ui', 'sans-serif'],
        num: ['"DM Mono"', 'ui-monospace', 'SFMono-Regular', 'monospace'],
      },
      borderRadius: {
        card: '6px',
        btn: '6px',
        field: '6px',
      },
      boxShadow: {
        // Small blue-tinted shadow. Used on the contact form only.
        rest: '0 1px 2px rgba(11, 58, 99, 0.05), 0 14px 28px -22px rgba(11, 58, 99, 0.3)',
      },
    },
  },
  plugins: [],
};
