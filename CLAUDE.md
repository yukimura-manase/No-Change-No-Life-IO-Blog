# CLAUDE.md

- 日本語で回答してください。

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

This is a WordPress site using the SANGO theme (Japanese premium theme) with a child theme for customizations. The site is hosted on ConoHa (Japanese hosting provider) and configured for Japanese content creation.

## Key Architecture

### Theme Structure

- **Parent Theme**: `/wp-content/themes/sango-theme/` - SANGO v2.19.6 premium theme
- **Child Theme**: `/wp-content/themes/sango-theme-child/` - Contains customizations
- **Theme Functions**: Child theme's `functions.php` loads custom styles and Gutenberg editor styles

### Critical Plugins

1. **SANGO Theme Gutenberg** (`/wp-content/plugins/sango-theme-gutenberg/`) - Custom Gutenberg blocks for SANGO theme
2. **SiteGuard WP Plugin** - Security plugin with custom login URL: `login_03968`
3. **WP Multibyte Patch** - Essential for Japanese text handling
4. **Rank Math SEO** - SEO management
5. **Contact Form 7** - Contact forms

### Security Configuration

- **Login URL**: Modified to `/login_03968/` by SiteGuard (NOT `/wp-admin/`)
- **Database**: ConoHa MySQL server (`mysql90.conoha.ne.jp`)
- **Protected Files**: `wp-signup.php` and `wp-activate.php` blocked via .htaccess

## Development Guidelines

### Theme Customization

All customizations should be made in the child theme:

- CSS: `/wp-content/themes/sango-theme-child/style.css`
- Gutenberg styles: `/wp-content/themes/sango-theme-child/my-gutenberg.css`
- PHP: `/wp-content/themes/sango-theme-child/functions.php`

### Working with SANGO Theme

- Parent theme files should never be modified directly
- Use child theme for all customizations
- SANGO has its own Gutenberg blocks via the dedicated plugin
- Theme includes performance optimizations (minified files)

### Language Considerations

- Site uses Japanese localization throughout
- WP Multibyte Patch is critical - do not disable
- All text should support multibyte characters
- Language files in `/wp-content/languages/`

### Plugin Development

When working with plugins:

- Check for existing composer.json in individual plugin directories
- Some plugins have their own build processes
- Respect plugin-specific architectures

## Common Tasks

### Accessing Admin Area

```
https://[domain]/login_03968/
```

(Note: Standard `/wp-admin/` redirects to custom login)

### Working with Cache

- Site uses Cache Clear ConoHa plugin
- Clear cache after theme/plugin changes
- Check ConoHa control panel for server-level caching

### Database Access

- Host: `mysql90.conoha.ne.jp`
- Database: `i9yer_86sm6d56`
- Charset: UTF-8

## Important Notes

1. **Security First**: This site has multiple security layers (SiteGuard, custom login URL, reCAPTCHA). Maintain these when making changes.

2. **Japanese Market Focus**: All features and customizations should consider Japanese users as the primary audience.

3. **Child Theme Only**: Never modify parent theme files. All customizations go in the child theme.

4. **Performance**: Site includes EWWW Image Optimizer with local binaries. Consider image optimization for any new uploads.

5. **Monetization**: Site uses Ad Invalid Click Protector, suggesting AdSense implementation. Be careful with ad-related code.

6. **Backup**: BackWPup was previously used (see `backwpup_readme.txt`). Ensure backups before major changes.
