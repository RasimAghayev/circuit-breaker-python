# Accessibility Statement

## Commitment

We are committed to making **circuit-breaker-python** accessible to everyone, including people with disabilities. We strive to conform to [WCAG 2.1 Level AA](https://www.w3.org/WAI/WCAG21/quickref/) standards.

## Current Status

This project is a **library/tool** rather than a user-facing application. Accessibility considerations primarily apply to:

- **Documentation**: Web-based docs should be accessible
- **CLI Output**: Terminal output should be readable
- **API Design**: Error messages should be clear and actionable
- **Examples**: Code examples should follow accessibility best practices

## Supported Standards

| Standard | Level | Status |
|----------|-------|--------|
| WCAG 2.1 | AA | In Progress |
| Section 508 | - | Planned |
| EN 301 549 | - | Planned |

## Known Limitations

- Documentation site may have accessibility gaps
- CLI tools may not support all screen readers equally
- Error messages may need improvement for clarity

## Reporting Accessibility Issues

If you encounter an accessibility barrier, please report it:
- **GitHub Issue**: Use [Documentation Template](.github/ISSUE_TEMPLATE/docs.md)
- **Email**: accessibility@RasimAghayev.com

Please include:
- Description of the barrier
- Steps to reproduce
- Assistive technology used (screen reader, etc.)
- Suggested improvement (if any)

## Testing

We test accessibility using:
- Automated tools (axe-core, Lighthouse)
- Manual keyboard navigation testing
- Screen reader testing (NVDA, VoiceOver)
- Color contrast analyzers

## Roadmap

- [ ] Audit documentation site for WCAG 2.1 AA compliance
- [ ] Improve CLI output for screen readers
- [ ] Add accessibility testing to CI pipeline
- [ ] Create accessible examples and tutorials
- [ ] Publish VPAT (Voluntary Product Accessibility Template)

## Resources

- [WCAG 2.1 Guidelines](https://www.w3.org/WAI/WCAG21/quickref/)
- [WAI-ARIA Authoring Practices](https://www.w3.org/WAI/ARIA/apg/)
- [WebAIM Checklist](https://webaim.org/standards/wcag/checklist)
- [Axe-core](https://github.com/dequelabs/axe-core)

---

*Last updated: 2026-12-09*
