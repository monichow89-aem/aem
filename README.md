# AEM Accordion

[Download the AEM Accordion package](https://github.com/monichow89-aem/aem/raw/refs/heads/main/packages/aem-accordion-1.0.0.zip) for AEM Package Manager.

A project-specific proxy for [Adobe Core Components Accordion v1](https://experienceleague.adobe.com/en/docs/experience-manager-core-components/using/wcm-components/accordion). It inherits Adobe's authoring dialog, markup, keyboard support and panel behavior.

## Install on a development author

1. Use AEM 6.5 or AEM as a Cloud Service SDK with Core Components installed. Verify that `core/wcm/components/accordion/v1/accordion` resolves.
2. Run `python3 build.py` from the repository root. Upload and install `dist/aem-accordion-1.0.0.zip` in AEM Package Manager. The package owns only `/apps/moni/components/accordion`. For Cloud Service deployments, include the component in your project's ui.apps module and its FileVault filter, then deploy via Cloud Manager.
3. Ensure your page loads the Core Accordion client library `core.wcm.components.accordion.v1` through the site's client libraries. Include the Core Components authoring support for panel containers in your project.
4. In the editable template's container policy, allow **Moni - Content → Accordion**. Configure the accordion policy to allow the child components you want, such as Text and Image.

## Try it

Add Accordion to a page. Create two named panels, add content to each, and enable single-item expansion. In Preview, open each panel with Enter or Space and confirm the previous panel closes. Disable single-item expansion and confirm both can stay open.

The resource type is `moni/components/accordion`. This repository contains a component package only. Your AEM site provides the page, template and styling.
