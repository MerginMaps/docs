---
description: Mergin Maps offers multiple subscription plans. Choose the one that fit your needs.

outline: deep
---

# Subscriptions and Invoicing
[[toc]]


## Subscription
Subscription details and pricing are summarised on our <MainDomainNameLink id="pricing" desc="pricing page"/>.

After signing up to <MainPlatformNameLink />, you can use your workspace for free during the **14 day trial**. After the trial, you can [choose your plan](#how-to-upgrade-a-subscription-from-the-trial-plan).

::: details Legacy subscription plans: Individual, Professional and Team plan
The subscription plans of <MainPlatformName /> may change over time as the platform evolves. You can decide to switch to a new plan anytime in the subscription management page.

Even if you still use a plan that is no longer offered, features included in this plan stay unaltered. For instance, previously-used *Individual* or *Professional* subscriptions did not include features such as [webmaps](../dashboard-maps/) or developer tools ([Python and C++ integrations](../../dev/integration/), [DB Sync](../../dev/dbsync/), [Media Sync](../../dev/media-sync/), [Work Packages](../../dev/work-packages/)). To use these features, you will have to switch one of the new plans.
:::

[Owners](../permissions/#workspace-member-roles-and-project-permissions) of the workspace can find the overview of the subscription plan, such as storage usage, number of projects and number of users in the workspace in the [**Subscription**](../dashboard/#subscriptions) tab on the <DashboardShortLink />. 

![Mergin Maps Dashboard Subscription tab](../dashboard/mergin-maps-dashboard-subscriptions.webp "Mergin Maps Dashboard Subscription tab")

## Subscriptions management portal
Subscriptions, payments and billing information are managed in our subscription management portal powered by Stripe.

**There are two ways to access the portal**:
- from [Mergin Maps dashboard](#accessing-subscription-management-portal-from-mergin-maps-dashboard) by owners of a workspace
- [using a link](#accessing-subscription-management-portal-directly-without-mergin-maps-account) by a person that has access to the email used in billing information

![Mergin Maps subscription plan overview](./stripe-merginmaps-subcription.webp "Mergin Maps subscription plan overview")

When logged into the portal, you can [update](#how-to-change-a-subscription) or [cancel](#how-to-cancel-a-subscription) your subscription, see upcoming charges, review your [billing and payment information](#billing-information-and-payment-method) and access [payment history and invoices](#invoices-and-payment-history).

### Accessing subscription management portal from Mergin Maps dashboard
If you are the owner of a workspace, you can access the subscription management portal from the <DashboardShortLink />.

To access the portal, navigate to the **Subscription** tab and click on **Manage Subscription**. You will be redirected to the subscription management portal.

![Mergin Maps Dashboard manage subscription](./dashboard-manage-subscriptions.webp "Mergin Maps Dashboard manage subscription")


### Accessing subscription management portal directly (without Mergin Maps account)
The subscription management portal can also accessed directly, without going through the <DashboardShortLink /> or having a <MainPlatformName /> account. This option may be useful if the person taking care of the payments does not need access to the projects and data, such as someone from the accounting department of your organisation. 

Note that the owner of the workspace needs to set up the appropriate email in the [billing information](#billing-information-and-payment-method). This email can then be used to access the portal.

To access the portal directly:
1. Navigate to the [**subscription management portal**](https://payments.merginmaps.com/p/login/14keYH711d32dz2144)

2. Enter the **email** that is used in your [billing information](#billing-information-and-payment-method) and click on **Send**
   ![Logging in to stripe with an email](./stripe-sign-in.webp "Logging in to stripe with an email")

3. You will get an email with a login link. Click on the link in the email and you will be redirected to the portal.

## Managing subscription

### How to upgrade a subscription from the trial plan
Once your trial expires, you can choose your new plan on <DashboardLink />.

Navigate to the **Subscription** tab and **Sign up**. You will be redirected to a checkout page. 

Note that the email you enter here will receive all billing-related information such as invoices or failed payments notifications.

If you are a business, check the **I'm purchasing as a business** :heavy_check_mark: option and fill out your business name and VAT number.
- the VAT number has to be associated with the entered (VAT registered) address
- the address you enter has to match the address registered with your payment method

![Subscription checkout](./stripe-checkout.webp "Subscription checkout")

#### How to request Academia or Non-profit plan
We support students, educators and registered non-profit organisations.

Visit <MainDomainNameLink id="pricing" desc="Mergin Maps pricing page"/>, where you can request free *Academia* plan or *Non-profit* plan.

![Mergin Maps Request Academia or Non-profit plan](./academia-non-profit-plan.webp "Mergin Maps Request Academia or Non-profit plan")

Click on the **Sign Up Now** button and fill out the form. We will review your application and if you meet our conditions, your workspace will get the Academia or Non-profit plan.

### How to change a subscription
1. Navigate to the [subscription management portal](#subscriptions-management-portal)

2. In the *Current subscription* section, click on the **Update subscription** button
   ![Update Mergin Maps subscription plan](./stripe-update-subscription.webp "Update Mergin Maps subscription plan")
   
3. Choose a *Monthly* or *Yearly* billing, select your new plan and **Continue**
   
4. Confirm your updates and proceed by clicking on the **Subscribe and pay** button

### How to pay via bank transfer
1. Navigate to the [subscription management portal](#subscriptions-management-portal)

2. If there is an unpaid invoice, you will see the amount due and the option to **Pay amount due**
  ![Stripe unpaid invoice](./stripe-unpaid-invoice.webp "Stripe unpaid invoice")
  
3. Use the provided bank details and reference for your bank transfer. 

   Here, you can also download the invoice.
  ![Stripe unpaid invoice](./stripe-bank-transfer.webp "Stripe unpaid invoice")

Note that you will also receive an email from the `@merginmaps.com` domain with the payment link that can be used to access the payment details. 

### How to cancel a subscription
1. Navigate to the [subscription management portal](#subscriptions-management-portal)

2. In the *Current subscription* section, click on **Cancel subscription**
   ![Cancel Mergin Maps Subscription](./stripe-cancel-subscription.webp "Cancel Mergin Maps Subscription")
   
3. Review the details and confirm that you want to cancel the plan by clicking **Cancel subscription**.

   Your subscription will be available to the end of your billing period.

## Billing information and payment method
1. Navigate to the [subscription management portal](#subscriptions-management-portal)

2. Here, you can see current billing information and payment method
   ![Payment method and billing information](./stripe-billing-info-payment-method.webp "Payment method and billing information")

:::warning
All billing-related information such as invoices or failed payments notifications will be sent to the email that is entered in the billing information.

Billing information will be displayed in invoices or receipts, so make sure they are entered correctly.
:::

### Updating billing information
The billing details associated with your subscription can be changed through the subscription management platform. You might need to do this e.g. when [transferring ownership of a workspace](../permissions/#how-to-transfer-ownership-of-a-workspace).

1. Navigate to the [subscription management portal](#subscriptions-management-portal)

2. Here, you can see your current billing details. 
   
   Click on **Update information** to change it.
   ![Subscription management portal Update billing information](./stripe-update-billing-info.webp "Subscription management - Update billing information")

:::warning
All billing-related information such as invoices or failed payments notifications will be sent to the email that is entered in the billing information.

Billing information will be displayed in invoices or receipts, so make sure they are entered correctly.
:::

### Adding and removing a payment method
When purchasing a subscription plan, you were asked to fill out your card information. 

You might want to change it later, e.g. to use a different card or when [transferring the ownership of a workspace](../permissions/#how-to-transfer-ownership-of-a-workspace). To add or remove a payment method associated with your <MainPlatformNameLink /> subscription:

1. Navigate to the [subscription management portal](#subscriptions-management-portal)

2. Here, you can see your current [payment methods](#billing-information-and-payment-method). 
   - to add a new card, click on **Add payment method** and fill out the details
   - to remove a card from your profile, click on the button next to the card and click **Delete**
   ![Add payment method](./stripe-add-payment-method.webp "Add payment method")

:::warning
Any active subscription requires a payment method. 

A card can be deleted only if there is another payment method available. To replace a card, you have to add a new card before removing the old one.
:::

## Invoices and payment history
1. Navigate to the [subscription management portal](#subscriptions-management-portal)

2. Here you can find the overview of payment history and invoices at the bottom of the page
   ![Invoices and Payment History](./invoices-history.webp "Invoices and Payment History")

4. Click on a payment to download your invoice or receipt.
   ![Mergin Maps Invoice](./invoice-receipt.webp "Mergin Maps Invoice")

