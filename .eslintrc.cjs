module.exports = {
  root: true,
  env: {
    browser: true,
    es2022: true,
    node: true
  },
  extends: ['eslint:recommended', 'plugin:astro/recommended', 'prettier'],
  ignorePatterns: [
    '.astro/',
    'dist/',
    'node_modules/',
    'src/design/tokens.json',
    'src/styles/design-theme.css'
  ],
  parserOptions: {
    ecmaVersion: 'latest',
    sourceType: 'module'
  },
  overrides: [
    {
      files: ['**/*.{ts,tsx}'],
      extends: ['plugin:@typescript-eslint/recommended'],
      parser: '@typescript-eslint/parser'
    },
    {
      files: ['**/*.astro'],
      parser: 'astro-eslint-parser',
      parserOptions: {
        extraFileExtensions: ['.astro'],
        parser: '@typescript-eslint/parser',
        sourceType: 'module'
      }
    },
    {
      files: ['**/*.cjs'],
      parserOptions: {
        sourceType: 'script'
      }
    }
  ]
};
