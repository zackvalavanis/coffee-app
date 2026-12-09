# Coffee Application 


## Introduction

- The application will (which will get named later) is a coffee shop simulator application. Essentially, users will be able to place orders on the application, cancel orders, and mock pay for orders. This is a mock application that will be a test case for future developements.  

## Who uses this
- Users of the application include 
  - Customers
  - Admins / Barista

## Features V1: 

### Barista: 
- Baristas will see orders by the effective_time
- Priority Queue based on effective_time
- Check orders 
- Fulfill Orders

### Customer: 
- Order
- Cancel Order 
  - Users can cancel until their order is popped off the queue
- Update Order 
  - Users can update until their order is popped off the queue
- Check your order
- Browse the menu
- Add to Cart
- Checkout
- Users can order without creating an account
  - Users with accounts get higher priority
  - Their orders sort by effective time 
  - Guests 
    - effective_time = order_time

  - Members 
    - effective_time = order_time - 5 minutes
  

## Features V2: 

### Barista: 
- Cancel Orders --> If they ran out of the ingredients
### Customer: 
- Cannot Checkout if ingredients are missing 
- Can't add to cart if ingredients are missing


## Pages

### Customer Pages

#### Home Page 

#### Order Status Page 
- Recieved 
- In progress
- Ready 
- Picked Up
- Cancelled

#### Menu Page

#### Checkout Page

#### Cart

#### Login Page 

#### Sign up Page



### Barista Pages

#### Login Page 

#### Order Queue Page 


## Backend Structure

<img width="682" height="567" alt="Screenshot 2026-12-09 at 3 30 53 PM" src="https://github.com/user-attachments/assets/222cf8e9-1ec9-4c75-b816-76c500e7dc56" />

> Table Schema Visualization from https://dbdiagram.io/d


## Endpoints

| # | Method | Path | What is Does | Who Uses It |
|--|--|--|--|--|
| 1 | GET | /menu-items | Lists everything on the Menu | Customer | 
| 2 | POST | /orders | Check out: Creates an order plus its order items | Customer | 
| 3 | PATCH | /orders | Users can edit their existing orders | Customer | 
| 4 | DELETE | /orders | Users can delete existing orders | Customer | 
| 5 | GET | /orders | Lists all of a users orders | Customer | 

## Tech Stack
- Python backend built with FastAPI
- React Typescript Frontend using VITE

