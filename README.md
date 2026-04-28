# Untitled UI for Frappe

<p align="center">
  <a href="https://aavatto.com" target="_blank">
    <img src="https://aavatto.com/wp-content/uploads/2021/07/logo-dark.svg" alt="Aavatto Logo" height="40" />
  </a>
</p>

<p align="center">
  Bringing <a href="https://untitledui.com" target="_blank">Untitled UI</a> design concepts to the <a href="https://frappeframework.com" target="_blank">Frappe Framework</a>.<br/>
  Built with ❤️ by <a href="https://aavatto.com" target="_blank">Aavatto</a>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Frappe-version--16-blue?style=flat-square" alt="Frappe v16" />
  <img src="https://img.shields.io/badge/build-no%20build%20required-brightgreen?style=flat-square" alt="No Build Required" />
  <img src="https://img.shields.io/badge/contributions-welcome-orange?style=flat-square" alt="Contributions Welcome" />
</p>

---

## Overview

**Untitled UI for Frappe** is a Frappe app that implements the [Untitled UI](https://untitledui.com) design system into the Frappe Framework — injecting polished, modern UI components that look and feel consistent with the Untitled UI spec.

The app works by **injecting CSS and JS files only**, meaning:

- ✅ No build step required
- ✅ No Node.js dependency
- ✅ Truly plug-and-play

---

## Components

### ✅ Currently Implemented

| Component  | Status  |
| ---------- | ------- |
| Button     | ✅ Done |
| Breadcrumb | ✅ Done |
| Sidebar    | ✅ Done |
| Input      | ✅ Done |
| Dropdown   | ✅ Done |

### 🗓️ Roadmap

- Migrate remaining Untitled UI components
- Revamp core Frappe components (Tables, Forms)
- Support for complex / composite components

---

## Installation

Make sure you have a working [Frappe bench](https://frappeframework.com/docs/user/en/installation) set up. This app is compatible with **Frappe version-16**.

```bash
# Step 1: Get the app
bench get-app <repo_url>

# Step 2: Install on your site
bench --site <sitename> install-app untitled_ui
```

---

## Compatibility

| Frappe Version       | Supported     |
| -------------------- | ------------- |
| Version 16           | ✅ Yes        |
| Version 15 and below | ❓ Not tested |

---

## Contributing

Contributions are welcome and appreciated! Whether it's a bug fix, a new component, or an improvement to an existing one — feel free to open a pull request.

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/my-component`)
3. Commit your changes (`git commit -m 'Add: MyComponent'`)
4. Push to your branch (`git push origin feature/my-component`)
5. Open a Pull Request

Please follow Frappe's [contribution guidelines](https://github.com/frappe/frappe/wiki/Contribution-Guidelines) where applicable.

---

## About Aavatto

[Aavatto Private Limited](https://aavatto.com) is an Ahmedabad-based IT consulting firm specializing in ERPNext and Frappe Framework implementations for domestic and international clients.

---

## License

This project is open source.

---

## ⭐ Support the Project

If this project saves you time or helps improve your Frappe apps, consider giving it a star on GitHub — it helps others discover it and keeps us motivated to build more!
