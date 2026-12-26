# AEM site components

[Download all 16 components in one AEM package](https://github.com/monichow89-aem/aem/raw/refs/heads/main/packages/aem-components-1.0.0.zip)

These proxies inherit their dialogs, rendering and behavior from [Adobe Core Components](https://github.com/adobe/aem-core-wcm-components). Each source link shows the exact Sling supertype. The resource type for each is `moni/components/<folder-name>`.

## Individual packages

| Component source | Core version | Download | Try in Preview |
| --- | --- | --- | --- |
| [Teaser](src/jcr_root/apps/moni/components/teaser/.content.xml) | v2 | [ZIP](https://github.com/monichow89-aem/aem/raw/refs/heads/main/packages/aem-teaser-1.0.0.zip) | Add an image, heading and call to action. Check the link. |
| [Experience Fragment](src/jcr_root/apps/moni/components/experiencefragment/.content.xml) | v2 | [ZIP](https://github.com/monichow89-aem/aem/raw/refs/heads/main/packages/aem-experiencefragment-1.0.0.zip) | Select an existing experience fragment variation and verify its layout. |
| [Container](src/jcr_root/apps/moni/components/container/.content.xml) | v1 | [ZIP](https://github.com/monichow89-aem/aem/raw/refs/heads/main/packages/aem-container-1.0.0.zip) | Allow Text in the child policy and drag a paragraph inside. |
| [Content Fragment](src/jcr_root/apps/moni/components/contentfragment/.content.xml) | v1 | [ZIP](https://github.com/monichow89-aem/aem/raw/refs/heads/main/packages/aem-contentfragment-1.0.0.zip) | Choose a DAM content fragment and display a specific element. |
| [Content Fragment List](src/jcr_root/apps/moni/components/contentfragmentlist/.content.xml) | v1 | [ZIP](https://github.com/monichow89-aem/aem/raw/refs/heads/main/packages/aem-contentfragmentlist-1.0.0.zip) | Choose a model and DAM folder containing matching fragments. |
| [List](src/jcr_root/apps/moni/components/list/.content.xml) | v4 | [ZIP](https://github.com/monichow89-aem/aem/raw/refs/heads/main/packages/aem-list-1.0.0.zip) | List child pages and check their order. |
| [Accordion](src/jcr_root/apps/moni/components/accordion/.content.xml) | v1 | [ZIP](https://github.com/monichow89-aem/aem/raw/refs/heads/main/packages/aem-accordion-1.0.0.zip) | Enable single expansion and toggle two panels using Enter. |
| [Tabs](src/jcr_root/apps/moni/components/tabs/.content.xml) | v1 | [ZIP](https://github.com/monichow89-aem/aem/raw/refs/heads/main/packages/aem-tabs-1.0.0.zip) | Add two panels and switch tabs with the arrow keys. |
| [Navigation](src/jcr_root/apps/moni/components/navigation/.content.xml) | v2 | [ZIP](https://github.com/monichow89-aem/aem/raw/refs/heads/main/packages/aem-navigation-1.0.0.zip) | Set the navigation root and verify nested pages. |
| [Image](src/jcr_root/apps/moni/components/image/.content.xml) | v3 | [ZIP](https://github.com/monichow89-aem/aem/raw/refs/heads/main/packages/aem-image-1.0.0.zip) | Select a DAM image and verify its alternative text. |
| [Text](src/jcr_root/apps/moni/components/text/.content.xml) | v2 | [ZIP](https://github.com/monichow89-aem/aem/raw/refs/heads/main/packages/aem-text-1.0.0.zip) | Format a paragraph and follow an inline link. |
| [Title](src/jcr_root/apps/moni/components/title/.content.xml) | v3 | [ZIP](https://github.com/monichow89-aem/aem/raw/refs/heads/main/packages/aem-title-1.0.0.zip) | Set a heading level and inspect the rendered heading. |
| [Button](src/jcr_root/apps/moni/components/button/.content.xml) | v2 | [ZIP](https://github.com/monichow89-aem/aem/raw/refs/heads/main/packages/aem-button-1.0.0.zip) | Add a label and verify the destination. |
| [Carousel](src/jcr_root/apps/moni/components/carousel/.content.xml) | v1 | [ZIP](https://github.com/monichow89-aem/aem/raw/refs/heads/main/packages/aem-carousel-1.0.0.zip) | Add two slides and use the next and previous controls. |
| [Embed](src/jcr_root/apps/moni/components/embed/.content.xml) | v2 | [ZIP](https://github.com/monichow89-aem/aem/raw/refs/heads/main/packages/aem-embed-1.0.0.zip) | Allow a provider in the policy and preview a supported URL. |
| [Breadcrumb](src/jcr_root/apps/moni/components/breadcrumb/.content.xml) | v3 | [ZIP](https://github.com/monichow89-aem/aem/raw/refs/heads/main/packages/aem-breadcrumb-1.0.0.zip) | Check ancestor links on a nested page. |

## Install and author

1. On a development AEM 6.5 author or local Cloud SDK, verify that the listed Core Component versions are installed. The packages contain only proxy definitions. Your site supplies templates, styles, client libraries and sample content.
2. Choose the combined package or individual ZIPs. They target the same component paths. Back up any customizations under those paths before installing through AEM Package Manager. For Cloud Service deployments, merge the selected definitions and filter roots into your project's ui.apps module and deploy through Cloud Manager.
3. In the editable template, edit the layout container policy and allow the desired components from **Moni - Content**. Configure permitted children for containers and panels. Include the relevant Core Component client libraries and panel editor support in your site.
4. Add components to a page and run the checks above. Fragment components need existing content. Publish referenced assets and pages before testing on Publish.

## Build

Run `python3 build.py` from the repository root to produce all packages under `dist/`. Each individual filter covers one component. The combined filter lists all 16 paths separately to preserve unrelated siblings. The checked-in downloads live in `packages/`.
