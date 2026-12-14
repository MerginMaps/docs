---
description: To select values from a drop-down menu in the form in Mergin Maps mobile app, you can use the Value Map or Value Relation widgets.
---

# Selecting Single or Multiple Values
[[toc]]

Selecting values from a drop-down menu is faster than typing them in manually and it also ensures that there are no typos or spelling variations. Additionally, it is possible to create [drill-down (cascade) forms](#drill-down-forms), where a value selected in one field can affect the options available in another field.

|<div style="width:150px"> Widget </div> |Preview in the <MobileAppNameShort />|
|:---:|:---:|
|[Drop-down menu with predefined values](#value-map) |![Mergin Maps mobile app value map field form](./mobile-form-valuemap-preview.webp "Mergin Maps mobile app value map field form")   |
|[Drop-down menu with values from another table, allowed multiple selection](#value-relation) |![Mergin Maps mobile app value relation field form](./mobile-form-value-relation-preview.webp "Mergin Maps mobile app value relation field form")   |

To select values from a drop-down menu in the form, you can use the Value Map or Value Relation widgets in QGIS. The field data type depends on the values that should be stored in the field, usually `Text (string)` or `Integer`. To [allow multiple selection](#value-relation), the field needs to be of `Text (string)` data type).

The **Value Relation** widget is a bit more complex as it uses another layer (usually a non-spatial table) as a source of values. However, it provides some benefits when compared to the simpler **Value Map** setup, such as:
- Option to select multiple values from the list
- The table used for the drop-down menu can be edited in the <MobileAppNameShort />. For example, if there is a value missing, you can [create it](../../field/mobile-features/#add-or-edit-non-spatial-features) during the field survey and use it immediately. The *Value Map* options can be managed only through QGIS.
- Searching the values: if you have a large list of values, it will become cumbersome to find the right value. With the *Value Relation* widget, you have the option to search for values in the list in the <MobileAppNameShort />.

:::tip Example projects available
The public project <MerginMapsProject id="documentation/form-widgets" /> contains both *Value Map* and *Value relation* widgets. Download or clone it to see the setup.

*Drill-down forms* are included in <MerginMapsProject id="documentation/form_setup" /> public project.
:::


## Value Map

Value map widget is used to select a value from a drop-down menu. Values are defined in the widget in layer properties in QGIS. They cannot be changed or added from the <MobileAppNameShort />. Only one value can be selected. 

If you want to use multiple selections in a field or need to add new values during the survey, check out the [Value Relation](#value-relation) widget.

:::tip Example project available
This public project <MerginMapsProject id="documentation/form-widgets" /> contains a Value Map field. Download or clone it to see the setup.
:::

Prefer a video? Here is a short tutorial about using Value Map widget:
<YouTube id="WjotOTIKaNo" title="Value Map" />

1. Right-click on a layer, select **Properties** and go to the **Attributes form** tab.
2. In the list of **Available Widgets** select the field you want to work with (here: `valuemap`)
3. In the **Widget Type** tab, select the **Value Map** option from the drop-down menu and fill in the table below. 
   **Value** is what will be stored in the field (these can be coded values or shortened names, here we use `1`, `2`, `3`). **Description** is what will be displayed in the form and in the attributes table (here: `value 1`, `value 2`, `value 3`).
4. **Apply** the changes. Don't forget to save and sync your project!

![QGIS value map field form](./qgis-form-valuemap.webp "QGIS value map field form")

Now you can select the value from a drop-down menu in the <MobileAppNameShort />:
![Mergin Maps mobile app value map field form](./mobile-form-valuemap.webp "Mergin Maps mobile app value map field form")


## Value Relation

The **Value Relation** widget is similar to the [Value Map](#value-map) widget, but the values for the drop-down menu come from another layer (usually a non-spatial table). 

:::tip Example project available
This public project <MerginMapsProject id="documentation/form-widgets" /> contains a Value Relation setup. Download or clone it to explore it in more detail.
:::

Prefer a video? Here is a short tutorial about using Value relations:
<YouTube id="Sm1PZRN8rLw" title="Value Relations" />

To have the option to safely add new values when working collaboratively, the value table should have a unique field with UUID values. This field should use the `uuid()` function as a [default value](../default-values/#examples-of-useful-default-values), so that every new entry has its UUID.

To set up **Value Relation** in QGIS:

1. Right-click on a layer, select **Properties** and go to the **Attributes form** tab.
2. In the list of **Available Widgets** select the field you want to work with (here: `value-relation-multi-select`)
3. In the **Widget Type** tab, select **Value Relation** from the drop-down menu and set it up as follows:
   - Select the **Layer** that contains the values (here: `value-relation-table`)
   - **Key column** is the field that contains the values (here: `uuid`)
   - **Value column** is the field that contains the alias (description) of the value (here: `value`)
   
   You can also set other options, such as:
   - **Order by** *Value*, so that values appear in alphabetical order
   - **Allow NULL value**
   - **Use completer** - to automatically use the search bar to find values from the list in the <MobileAppNameShort /> (recommended for fields with many values)
   - **Allow multiple selections** - if you want to have the option to select multiple values
4. **Apply** the changes. Don't forget to save and sync your project!

![QGIS value relation field form](./qgis-form-value-relation-multiselect.webp "QGIS value relation field form")

:::danger Using UUID as key field
**Why UUID?** FID can be changed during [synchronisation](../../manage/synchronisation/). If multiple surveyors add new entries to the value table, features can end up with wrong values. 

On the other hand, <QGISHelp ver="latest" link="user_manual/expressions/functions_list.html#uuid" text="UUID" /> (Universally Unique Identifier) is guaranteed to be unique and will not be changed when synced. Therefore, we recommend using UUID if you want to add new values during the survey.
:::

When you open the field with **Value Relation** in the <MobileAppNameShort />, you will be able to select a value or multiple values from the list.

![Mergin Maps mobile app value relation multiple selection](./mobile-form-value-relation.webp "Mergin Maps mobile app value relation multiple selection")

If you use the **Use completer** option for the value relation field, the search bar and keyboard appear automatically, making it easier to search for a value from the list.

![Mergin Maps mobile app value relation completer](./mobile-form-value-relation-completer.webp "Mergin Maps mobile app value relation completer")


## Drill-down forms
Drill-down or cascade forms enable to list values in a field depending on a value selected in another field. 

:::tip Example project available
Clone <MerginMapsProject id="documentation/form_setup" /> to explore drill-down forms.
:::

Prefer a video? Here is a short tutorial about drill-down forms:
<YouTube id="bXRclQFQFFE" title="Drill-down forms" />

### How to set up drill-down forms
Here, we have a layer named `landuse` that has fields such as *Land use*, *Type*, *Plant type*. Values that can be filled in these fields depend on the previous choices: if we select `Farmland` as the *Land use*, the *Type* field drop-down menu offers options such as `Cereals`, `Oil plants` or `Vegetables`. Subsequently, the *Plant type* field has only options that are relevant for the selected type of land use.

![QGIS drill-down form](./qgis-drill-down-form.webp "QGIS drill-down form")

First, let us explore the structure of value tables that are used to set up drill-down forms. In the example project, *Land use* field uses `plant-habitat` value table that has following fields:

![QGIS category value table](./qgis-table-habitat.webp "QGIS category value table")

The *Type* field refers to the `plant-type` value table. In this table, there is a field `habitat-code` that refers to a specific `code` value from the `plant-habitat` table. 
For instance, the `FAR` habitat code (standing for *Farmland*) is used as the `habitat-code` for *Cereals, Vegetables, Oil plants* as these are applicable farmland types.

![QGIS type value table](./qgis-table-type.webp "QGIS type value table")

Similarly, the *Plant type* field uses the `plant-sub-type` value table that contains a `Code` field that refers to specific types from the `plant-type` table.
For instance, the `CER` type code is applied for *Wheat, Rye, Barley, Maize*, meaning these types of plants belong to the *Cereals* category.

![QGIS subtype value table](./qgis-table-subtype.webp "QGIS subtype value table")

To set up drill-down forms:
1. Right-click on a survey layer, select **Properties** and go to the **Attributes form** tab
2. The `habitat` field aliased as *Land use* is set up using the **Value relation** widget. Values are defined in the `plant-habitat` table:
   - **Key column** is the field that contains the values (here: `code`)
   - **Value column** is the field that contains the alias (description) of the value (here: `desc`)

   ![QGIS form value relation](./qgis-form-value-relation.webp "QGIS form value relation")

3. The `type` field (aliased as *Type*) uses the **Value relation** widget with values from the `plant-type` table:
   - **Key column** is the field that contains the values (here: `Code`)
   - **Value column** is the field that contains the alias (description) of the value (here: `Description`)
   - **Filter expression**: `"habitat-code"= current_value('habitat')` is used to limit the options in the drop-down menu to values where the `habitat-code` of the value is the same as the current value of the `habitat` field.
    ![QGIS form value relation filter expression](./qgis-form-value-relation-expression.webp "QGIS form value relation filter expression")

4. Likewise, the `subtype` field (aliased as *Plant type*) uses the **Value relation** widget with values defined in the `plant-sub-type` table:
   - **Key column** is the field that contains the values (here: `id`)
   - **Value column** is the field that contains the alias (description) of the value (here: `Species`)
   - **Filter expression**: `"Code" = current_value('type')`
    ![QGIS form value relation filter expression](./qgis-form-value-relation-expression-subtype.webp "QGIS form value relation filter expression")

And this is how the drill-down form looks in the <MobileAppNameShort />. After selecting *Land use: Farmland*, the *Type* field only offers values `Cereals`, `Oil plants` or `Vegetables`. After selecting `Cereals`, the *Plant type* offers only relevant options such as `Wheat`, `Rye` or `Barley`.

![Mergin Maps mobile app drill-down form](./mobile-drill-down-form.webp "Mergin Maps mobile app drill-down form")
