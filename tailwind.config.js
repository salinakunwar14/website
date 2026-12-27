/** @type {import('tailwindcss').Config} */
module.exports = {
  content: ['./templates/**/*.html'],
  theme: {
    extend: {
      colors: {
        ink: '#14251F',
        forest: '#1E3A0E',
        'forest-deep': '#16290A',
        paper: '#FBF8F2',
        mint: '#EAF4DF',
        accent: '#377018',
        'accent-deep': '#2F6A12',
        caution: '#E9B04B',
        body: '#55655F',
        muted: '#5F6F69',
        line: '#E5E7DF',
        'on-forest': {
          DEFAULT: '#E8F2E2',
          soft: '#C2D5B8',
          mute: '#A9BDA0',
        },
        danger: '#B42318',
        'danger-bg': '#FDF1F0',
        'danger-line': '#F0B4AE',
        success: '#B9D9A8',
      },
      fontFamily: {
        heading: ['"Fraunces"', 'Georgia', 'serif'],
        body: ['"DM Sans"', 'system-ui', 'sans-serif'],
        hand: ['"Caveat"', '"Segoe Script"', 'cursive'],
      },
      borderRadius: {
        card: '12px',
        btn: '10px',
        field: '8px',
      },
      boxShadow: {
        rest: '0 1px 2px rgba(20, 37, 31, 0.06), 0 8px 24px -16px rgba(20, 37, 31, 0.18)',
        raised: '0 12px 28px -16px rgba(20, 37, 31, 0.32)',
      },
    },
  },
  plugins: [],
};
