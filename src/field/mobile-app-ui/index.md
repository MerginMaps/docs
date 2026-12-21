---
description: See how to navigate the mobile app, work with projects, survey and explore features, track position, access GPS info, synchronise changes and much more.

outline: deep
---

# Mergin Maps Mobile App Interface
[[toc]]

Below is a description of various items within the user interface of <MobileAppName />. Note that some features of the <MobileAppNameShort /> require access to your location, so we recommend enabling location services on your device.

![Mergin Maps mobile app user interface](./mobile-app-ui.webp "Mergin Maps mobile app user interface")

:::tip Mobile app tutorials available
To get familiar with the <MobileAppNameShort />, we recommend going through our [Get Started tutorials](../../tutorials/capturing-first-data/).
:::


## Main page, projects and account details
On the main page of the <MobileAppNameShort />, there are three tabs in the bottom navigation bar:
- [**Home**](#home) contains the overview of downloaded projects
- [**Projects**](#projects) displays all projects in the current workspace available for download
- [**Explore**](#explore) includes the list of all [public](../../manage/project-advanced/#make-your-project-public-private) projects

The account icon in the right upper corner of the screen can be used to [manage the account and workspaces](#workspaces-and-mergin-maps-account) in the <MobileAppNameShort />.

### Home
In the **Home** tab, you can find the list of projects that are downloaded to your mobile device, including local projects that are yet to be synchronised to <MainPlatformNameLink />.

![Mergin Maps mobile app Home tab](./mobile-app-home.webp "Mergin Maps mobile app Home tab")

- Open a project by tapping on its name
- Use the **Create project** button to create a new project in the <MobileAppNameShort />. For detailed steps, go to [Create a project in Mergin Maps mobile app](../../manage/create-project/#create-a-project-in-mergin-maps-mobile-app).
- Use the button next to the project name to upload a local project to the cloud, synchronise the project, see local changes or remove the project from your device

### Projects
The **Projects** tab contains the list of all projects in your current [workspace](../../manage/workspaces/). The workspace name is displayed on the top of the screen (here: `my-team`).

![Mergin Maps mobile app Projects tab](./mobile-app-projects.webp "Mergin Maps mobile app Projects tab")

- Tap the **Download** button next to the project name to download it to your mobile device
- For projects that are already downloaded to your device, you can use the button next to the project name to synchronise the project, see local changes or remove the project from your device

:::tip Switching workspace
If you need to download a project from another workspace, you need to [switch to this workspace in the mobile app](../../manage/workspaces/#switch-workspaces-in-mergin-maps-mobile-app) first.
:::

### Explore
In the **Explore** tab, you can browse [public](../../manage/project-advanced/#make-your-project-public-private) projects.

![Mergin Maps mobile app Projects tab](./mobile-app-explore.webp "Mergin Maps mobile app Explore tab")

Use the search bar to narrow the results. Public projects can be downloaded and opened on your mobile device, however, you cannot synchronise your local changes unless you have appropriate [permissions](../../manage/permissions/).

### Workspaces and Mergin Maps account
Your <MainPlatformNameLink /> account can be accessed by tapping the icon on the top right of the main page. 

Here, you can [sign up to <MainPlatformName />](../../setup/sign-up-to-mergin-maps/#from-mergin-maps-mobile-app) or sign in if you already have a <MainPlatformNameLink /> account. If you are already logged in, you will see your account details.

![Account details in Mergin Maps mobile app](./mobile-app-account-info.webp "Account details in Mergin Maps mobile app")

- The current workspace (here: `my team`) is displayed in the **Workspaces** section. Tap on it to [switch to another workspace](../../manage/workspaces/#switch-workspaces-in-mergin-maps-mobile-app) or to [create a new workspace](../../manage/workspaces/#how-to-create-a-new-workspace).
   ![Mergin Maps mobile app Selecting workspace](./mobile-app-switching-workspace.webp "Mergin Maps mobile app Selecting workspace")

- **Manage Account** is a shortcut to the <DashboardShortLink /> where you can manage your projects, workspaces and subscriptions
- **Sign out** to sign out or to switch to a different account
- **Close account** can be used to delete your account within the <MobileAppNameShort />

:::danger Closing account
Be careful! If you delete your account, you will lose access to your <MainPlatformName /> projects both on the mobile device and on the <DashboardShortLink />.
:::


## Working with a project
A project is opened by tapping its name in the [Home](#home) or in the [Projects](#projects) tab. You have to download the project in order to be able to work with it.

::: tip Working with a project as a reader
This section describes the interface for users who can add or edit features based on their [permissions](../../manage/permissions/). The reader's interface is described [below](#working-with-a-project-as-a-reader) as they do not see buttons related to editing.
:::

### Map window
When a project is opened, you will see the map window. 

The map can be moved by dragging around and zoomed in/out by pinching open/close.

![A project opened in Mergin Maps mobile app](./mobile-app-project-opened.webp "A project opened in Mergin Maps mobile app")

Your location is displayed on the map. Tapping the **location button** in the bottom-right corner of the screen centres the map on your current position and keeps it centred as you move. If you move the map manually, the *auto-centre* mode turns off automatically. 

![Mergin Maps mobile app centre to current position](./mobile-app-center-to-current-position.webp "Mergin Maps mobile app centre to current position") 

As a preview feature, you can also rotate the map using two fingers. This option can be enabled in [Settings](#general). 

![Mergin Maps mobile app rotate map](./map-rotation.webp "Mergin Maps mobile app rotate map")

When the map is rotated, a compass appears, showing the current orientation. Tap the **compass button** to realign the map with north. 

The map can also follow your current direction: tap the **location button** once to centre it to your position, then tap it again to activate the *follow-direction* mode.

![Mergin Maps mobile app rotate map](./mobile-app-rotate-map.webp "Mergin Maps mobile app rotate map")



### Exploring features on a map
Tapping on a feature on the map displays the attributes form.

For overlaying features, tap and hold to get a list of features. Select one from the list to open its attributes form.

![Mergin Maps mobile app multi-feature selection](./mobile-app-multiselect.webp "Mergin Maps mobile app multi-feature selection")

### GPS info{#current-position-and-gps-info}
To see the GPS info, you have to enable location services in your mobile device. 

In the left bottom corner of the screen, there is a **GPS** button that displays the GPS accuracy as reported by your mobile device. The colour of the button denotes the accuracy threshold set in [GPS settings](#gps-settings) in the <MobileAppNameShort />.

Tapping the GPS accuracy button opens the GPS info panel:
![GPS info panel](./mobile-app-gps-info.webp "GPS info panel") 

- **Source**
   - *Internal* or *Internal (fused)* for the GPS of the mobile device
   - the name of the receiver for [external GPS](../external_gps/) receiver connected via Bluetooth
- **Longitude, Latitude**: current position
- **X, Y**: current position in the project's coordinate reference system
- **Horizontal** and **Vertical accuracy** of the GPS position
- **Altitude**: orthometric height
   - for *Internal* or *Internal (fused)* GPS, it is calculated from the ellipsoidal height using the <NoSpellcheck id="EGM96" /> geoid model by adding the geoid height (undulation) 
   - for *[external GPS](../external_gps/)*, it is the orthometric height as reported by the external GPS
- **Satellites (in use/view)**: number of satellites
- **Speed**
- **Last fix**: time of the last received GPS position
- **GPS antenna height** that can be set in [GPS settings](#gps-settings)
- **Geoid separation**: geoid height (undulation)
   - calculated from the <NoSpellcheck id="EGM96" /> geoid model for *Internal* or *Internal (fused)* GPS
   - as reported by the *[external GPS](../external_gps/)*

### Sync
The **Sync** button can be used to synchronise changes during the field survey. 

It also indicates that synchronisation is in progress.

![Mergin Maps mobile app Sync button](./mobile-app-sync.webp "Mergin Maps mobile app Sync button")


### Add
Tap the **Add** button to enter the *recording mode* so you are able to [survey new features](../mobile-features/). 
![Mergin Maps mobile app Add button](./mobile-app-add-button-record-mode.webp "Mergin Maps mobile app Add button") 

The **active layer** currently used for the survey is displayed on the top of the screen. Tap on it to choose another active layer from editable layers in the project.
![Active survey layer](./mobile-app-active-layer.webp "Active survey layer")

:::tip Surveying features
[How to Add, Edit, Delete Features](../mobile-features) will show you how to capture points, lines and polygons in <MobileAppName /> as well as how to edit their geometry and attributes.
:::

### Layers
Tap the **Layers** button to display the layers in your project. 

Here, you can toggle specific layers on and off to change their visibility on the map, see layers legend, and browse features in the layers. 

More details can be found in [Layers in Mergin Maps Mobile App](../layers/).

![Mergin Maps mobile app Layers](./mobile-app-layers.webp "Mergin Maps mobile app Layers")


### More options: Zoom to project, Map themes, Position tracking, Measure, Local changes, Settings
The **More** button opens a list of additional options

![Mergin Maps mobile app More options](./mobile-app-more-options.webp "Mergin Maps mobile app More options")

- **Projects**: a shortcut to the main page of the <MobileAppNameShort />
- [**Zoom to project**](../../gis/features/#project-extent): zoom to the extent of all visible layers within the project. The project extent can be set in [QGIS in Project Properties](../../gis/features/#project-extent).
- [**Map themes**](../../gis/setup_themes/): a list of map themes set up in a <MainPlatformName /> project in QGIS
- [**Filters**](../filtering/): to filter features on the map
- [**Position tracking**](../tracking/): to start tracking of your tracks during the field survey
- [**Measure**](../measure/): measure length or area on the map
- **Local changes**: the overview of your local changes to be synchronised
   ![Mergin maps mobile app Local changes](./mobile-app-local-changes.webp "Mergin maps mobile app Local changes")
- [**Settings**](#settings): to set up the <MobileAppNameShort />

## Settings
To open the **Settings**, tap the **More** button. In Settings, you can find [GPS](#gps-settings), [Streaming mode](#streaming-mode-settings) and [Recording settings](#recording-settings) as well as [General](#general) information about the <MobileAppNameShort />.

![Mergin maps mobile app Settings](./mobile-app-open-settings.webp "Mergin maps mobile app Settings")

### GPS settings
- **GPS accuracy threshold**: value used to change the colour of GPS accuracy indicator to yellow
- **Manage GPS receivers**: option to switch between internal, internal (fused) and external GPS receiver. See [External GPS](../external_gps/) for more details.
- **GPS antenna height**: option to enter the height of a GPS antenna (e.g. when a surveying pole is used)

![Mergin Maps mobile app GPS Settings](./mobile-app-gps-settings.webp "Mergin Maps mobile app GPS settings")

### Streaming mode settings
[**Streaming mode**](../mobile-features/#streaming-mode) can be used when surveying lines or polygons to capture vertices based on the GPS location.
- **Interval threshold type**: the type of interval in streaming mode, can be set to *Time elapsed* or *Distance travelled* .
- **Threshold interval** the interval of recording vertices

![Mergin Maps mobile app Streaming mode](./mobile-app-settings-streaming.webp "Mergin Maps mobile app Streaming mode")

### Recording settings
**Recording** setting provides these options:
- [**Reuse last value option**](../reuse-last-values/): if used, last entered values of selected attributes will be automatically filled in when creating a new feature
- **Automatically sync changes**: if used, local changes will be synchronised automatically
- **Auto-lock position**: if used, the <MobileAppNameShort /> will centre to your GPS position when you start the recording
- **Touch Feedback** can be set to sound, vibration or sound and vibration feedback when adding a feature. Note that the *haptic feedback* (vibrations, sounds) needs to be enabled on your mobile device.

![Mergin Maps mobile app recording settings](./mobile-app-settings-recording.webp "Mergin Maps mobile app recording settings")


### General
- **Startup behaviour** - choose whether to open the *Recent project* or the *[Project home](#home)* when you launch the <MobileAppNameShort />
- **Map rotation (preview)**: when enabled, the map can be rotated
- [Send anonymous usage data](../../misc/telemetry/)
- **About** - information about the <MobileAppNameShort />
- **Changelog** - information about new features and changes
- **Help** - a shortcut to this documentation
- [<MainPlatformName /> Privacy policy](https://merginmaps.com/privacy-policy)
- [<MainPlatformName /> Terms of service](https://merginmaps.com/licenses/terms-of-service)
- [Diagnostic log](../../misc/troubleshoot/#diagnostic-log-on-mergin-maps-mobile-app)

![Mergin Maps mobile app settings general](./mobile-app-settings-general.webp "Mergin Maps mobile app settings general")


## Working with a project as a reader
Users who have read [permission](../../manage/permissions/) to a project do not see some of the editing options that were described in the [Working with a project](#working-with-a-project). Readers can open projects in the <MobileAppNameShort />, [explore](#exploring-features-on-a-map) features on the map, work with [layers](#layers) and use most of the tools in the same manner as users with editing permission.

However, the bottom toolbar contains the **Projects** button that serves as a shortcut to the main page of the <MobileAppNameShort />. For users with editing permission, this button is located in [More options](#more-options-zoom-to-project-map-themes-position-tracking-measure-local-changes-settings).

![A project opened in Mergin Maps mobile app - reader user role](./mobile-app-project-reader.webp "A project opened in Mergin Maps mobile app - reader user role")
