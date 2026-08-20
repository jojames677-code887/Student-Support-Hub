# ระบบบริการขายตั๋วหนังผ่านแอปพลิเคชัน — Class Diagram

เอกสารออกแบบเชิงวัตถุ (Object-Oriented Design) ของระบบจองและขายตั๋วภาพยนตร์ผ่านแอปพลิเคชันมือถือ

| รายการ | ไฟล์ |
| --- | --- |
| ไฟล์ไดอะแกรมสำหรับ Diagrams.net | [`movie-ticket-class-diagram.drawio`](./movie-ticket-class-diagram.drawio) |
| เอกสารอธิบาย (ไฟล์นี้) | `movie-ticket-class-diagram.md` |

## วิธีเปิดไฟล์ใน Diagrams.net

1. เปิดเว็บ <https://app.diagrams.net> (หรือโปรแกรม draw.io Desktop)
2. เลือก **File → Open From → Device...**
3. เลือกไฟล์ `docs/movie-ticket-class-diagram.drawio`
4. แก้ไข/จัดตำแหน่งได้ตามต้องการ แล้ว Export เป็น PNG / PDF ผ่าน **File → Export as**

---

## 1. การกำหนด Class ในระบบ

ระบบแบ่งคลาสออกเป็น 5 กลุ่มตามหน้าที่ รวมทั้งหมด **18 คลาส** และ **5 Enumeration**

### กลุ่มที่ 1 : ผู้ใช้งาน (Actor)

| Class | หน้าที่ |
| --- | --- |
| `User` *(abstract)* | คลาสแม่ของผู้ใช้ทุกประเภท เก็บข้อมูลบัญชีและการเข้าสู่ระบบ |
| `Customer` | ลูกค้าที่ค้นหาหนัง เลือกรอบ จองที่นั่ง และชำระเงิน |
| `Admin` | ผู้ดูแลระบบ จัดการข้อมูลหนัง รอบฉาย โปรโมชัน และดูรายงานยอดขาย |
| `Review` | รีวิว/คะแนนที่ลูกค้าให้กับภาพยนตร์ |

### กลุ่มที่ 2 : ข้อมูลภาพยนตร์ (Catalog)

| Class | หน้าที่ |
| --- | --- |
| `Movie` | ข้อมูลภาพยนตร์ เช่น ชื่อเรื่อง แนว ความยาว เรตติ้ง โปสเตอร์ |
| `Showtime` | รอบฉาย ระบุวัน–เวลา ราคาเริ่มต้น และจำนวนที่นั่งว่าง |

### กลุ่มที่ 3 : สถานที่ (Venue)

| Class | หน้าที่ |
| --- | --- |
| `Cinema` | สาขาโรงภาพยนตร์ |
| `Theater` | โรงฉายภายในสาขา ระบุระบบภาพ/เสียงและจำนวนที่นั่ง |
| `Seat` | ที่นั่งแต่ละตัว ระบุแถว หมายเลข ประเภท และสถานะ |

### กลุ่มที่ 4 : ธุรกรรมการจอง (Transaction)

| Class | หน้าที่ |
| --- | --- |
| `Booking` | ใบจอง 1 รายการ รวมตั๋วหลายใบ คำนวณยอดรวมและส่วนลด |
| `Ticket` | ตั๋ว 1 ใบ = 1 ที่นั่ง มี QR Code สำหรับสแกนเข้าโรง |
| `Notification` | การแจ้งเตือนที่ส่งให้ลูกค้า (Push / SMS / Email) |

### กลุ่มที่ 5 : การชำระเงินและส่งเสริมการขาย (Payment)

| Class | หน้าที่ |
| --- | --- |
| `Payment` | รายการชำระเงินของใบจอง |
| `PaymentMethod` *(interface)* | สัญญาของช่องทางชำระเงิน |
| `CreditCardPayment` | ชำระผ่านบัตรเครดิต/เดบิต |
| `QRPromptPayPayment` | ชำระผ่าน QR PromptPay |
| `EWalletPayment` | ชำระผ่านกระเป๋าเงินอิเล็กทรอนิกส์ |
| `Promotion` | คูปอง/ส่วนลด กำหนดเงื่อนไขและโควตา |

### Enumeration (ชนิดข้อมูลแบบกำหนดค่าคงที่)

| Enumeration | ค่าที่เป็นไปได้ |
| --- | --- |
| `MemberTier` | `SILVER`, `GOLD`, `PLATINUM` |
| `SeatType` | `NORMAL`, `PREMIUM`, `HONEYMOON`, `SOFA` |
| `SeatStatus` | `AVAILABLE`, `LOCKED`, `BOOKED` |
| `BookingStatus` | `PENDING`, `CONFIRMED`, `CANCELLED`, `EXPIRED`, `COMPLETED` |
| `PaymentStatus` | `WAITING`, `PAID`, `FAILED`, `REFUNDED` |

---

## 2. Class Diagram

> ภาพด้านล่างเป็นเวอร์ชันแสดงผลบน GitHub ส่วนไฟล์ที่แก้ไขได้จริงคือ `.drawio`

```mermaid
classDiagram
    direction LR

    class User {
        <<abstract>>
        -String userId
        -String username
        -String password
        -String fullName
        -String email
        -String phoneNo
        -DateTime createdAt
        -Boolean isActive
        +register() Boolean
        +login(String username, String pwd) Boolean
        +logout() void
        +updateProfile(Map data) void
        +changePassword(String old, String new) Boolean
    }

    class Customer {
        -String customerId
        -MemberTier memberTier
        -int point
        -Date birthDate
        -List~String~ favoriteGenre
        +searchMovie(String keyword) List~Movie~
        +viewShowtime(Movie m, Date d) List~Showtime~
        +createBooking(Showtime s, List~Seat~ seats) Booking
        +cancelBooking(String bookingId) Boolean
        +viewBookingHistory() List~Booking~
        +redeemPoint(int point) double
    }

    class Admin {
        -String adminId
        -String role
        -String cinemaCode
        +addMovie(Movie m) void
        +updateMovie(Movie m) void
        +removeMovie(String movieId) void
        +createShowtime(Showtime s) void
        +managePromotion(Promotion p) void
        +viewSalesReport(Date from, Date to) Report
    }

    class Movie {
        -String movieId
        -String title
        -String genre
        -int duration
        -String rating
        -String language
        -String subtitle
        -String director
        -String synopsis
        -String posterUrl
        -Date releaseDate
        -double averageScore
        +getDetail() String
        +getShowtimes(Date d) List~Showtime~
        +isNowShowing() Boolean
        +updateAverageScore() void
    }

    class Cinema {
        -String cinemaId
        -String name
        -String address
        -String province
        -String phoneNo
        -Time openTime
        -Time closeTime
        +getTheaters() List~Theater~
        +getShowtimes(Date d) List~Showtime~
        +addTheater(Theater t) void
    }

    class Theater {
        -String theaterId
        -int theaterNo
        -String screenType
        -String soundSystem
        -int totalSeat
        +getSeatLayout() List~Seat~
        +countAvailableSeat(Showtime s) int
    }

    class Seat {
        -String seatId
        -String rowLabel
        -int seatNo
        -SeatType seatType
        -double extraPrice
        -SeatStatus status
        +isAvailable() Boolean
        +lock() void
        +release() void
        +calcPrice(double basePrice) double
    }

    class Showtime {
        -String showtimeId
        -Date showDate
        -Time startTime
        -Time endTime
        -double basePrice
        -String soundTrack
        -int availableSeat
        +getAvailableSeats() List~Seat~
        +reserveSeat(List~Seat~ seats) Boolean
        +releaseSeat(List~Seat~ seats) void
        +isSoldOut() Boolean
    }

    class Booking {
        -String bookingId
        -DateTime bookingDate
        -int quantity
        -double subTotal
        -double discount
        -double totalAmount
        -BookingStatus status
        -DateTime expireTime
        +addTicket(Ticket t) void
        +applyPromotion(Promotion p) double
        +calculateTotal() double
        +confirm() Boolean
        +cancel() Boolean
        +generateQRCode() String
    }

    class Ticket {
        -String ticketId
        -String seatNo
        -double price
        -String ticketType
        -String qrCode
        -Boolean isUsed
        +issue() void
        +validate() Boolean
        +refund() Boolean
        +printTicket() String
    }

    class Payment {
        -String paymentId
        -double amount
        -DateTime paymentDate
        -PaymentStatus status
        -String refNo
        +pay() Boolean
        +refund() Boolean
        +getReceipt() String
    }

    class PaymentMethod {
        <<interface>>
        +authorize(double amount) Boolean
        +capture(String refNo) Boolean
        +refund(double amount) Boolean
    }

    class CreditCardPayment {
        -String cardNo
        -String cardHolder
        -String expiryDate
        -String cvv
        +authorize(double amount) Boolean
        +capture(String refNo) Boolean
        +refund(double amount) Boolean
    }

    class QRPromptPayPayment {
        -String qrRef
        -String bankCode
        -DateTime expireAt
        +authorize(double amount) Boolean
        +capture(String refNo) Boolean
        +refund(double amount) Boolean
    }

    class EWalletPayment {
        -String walletProvider
        -String walletAccount
        +authorize(double amount) Boolean
        +capture(String refNo) Boolean
        +refund(double amount) Boolean
    }

    class Promotion {
        -String promotionId
        -String code
        -String name
        -String discountType
        -double discountValue
        -double minPurchase
        -Date startDate
        -Date endDate
        -int quota
        +isValid(Date d) Boolean
        +calcDiscount(double amount) double
        +decreaseQuota() void
    }

    class Review {
        -String reviewId
        -double score
        -String comment
        -DateTime reviewDate
        +post() void
        +edit(String comment, double score) void
        +delete() Boolean
    }

    class Notification {
        -String notiId
        -String title
        -String message
        -String channel
        -DateTime sendAt
        -Boolean isRead
        +send() Boolean
        +markAsRead() void
    }

    class MemberTier {
        <<enumeration>>
        SILVER
        GOLD
        PLATINUM
    }
    class SeatType {
        <<enumeration>>
        NORMAL
        PREMIUM
        HONEYMOON
        SOFA
    }
    class SeatStatus {
        <<enumeration>>
        AVAILABLE
        LOCKED
        BOOKED
    }
    class BookingStatus {
        <<enumeration>>
        PENDING
        CONFIRMED
        CANCELLED
        EXPIRED
        COMPLETED
    }
    class PaymentStatus {
        <<enumeration>>
        WAITING
        PAID
        FAILED
        REFUNDED
    }

    User <|-- Customer
    User <|-- Admin

    Customer "1" --> "0..*" Booking : ทำการจอง
    Customer "1" --> "0..*" Review : เขียนรีวิว
    Customer "1" --> "0..*" Notification : ได้รับแจ้งเตือน
    Customer ..> MemberTier

    Admin ..> Movie : จัดการ
    Admin ..> Promotion : จัดการ

    Cinema "1" *-- "1..*" Theater : มีโรงฉาย
    Theater "1" *-- "1..*" Seat : มีที่นั่ง
    Theater "1" o-- "0..*" Showtime : ใช้ฉาย
    Movie "1" --> "0..*" Showtime : ถูกจัดรอบ
    Movie "1" --> "0..*" Review : ถูกรีวิว

    Booking "1" *-- "1..*" Ticket : ประกอบด้วย
    Booking "1" *-- "1" Payment : ชำระโดย
    Booking "0..*" --> "1" Showtime : จองรอบ
    Booking "0..*" -- "0..1" Promotion : ใช้ส่วนลด
    Booking ..> BookingStatus

    Ticket "0..1" --> "1" Seat : ระบุที่นั่ง
    Seat ..> SeatType
    Seat ..> SeatStatus

    Payment "1" --> "1" PaymentMethod : ใช้ช่องทาง
    Payment ..> PaymentStatus
    PaymentMethod <|.. CreditCardPayment
    PaymentMethod <|.. QRPromptPayPayment
    PaymentMethod <|.. EWalletPayment
```

---

## 3. ความสัมพันธ์ระหว่าง Class (Relationships)

| ต้นทาง | ปลายทาง | ชนิดความสัมพันธ์ | Multiplicity | คำอธิบาย |
| --- | --- | --- | --- | --- |
| `Customer` | `User` | Generalization (สืบทอด) | — | ลูกค้าเป็นผู้ใช้ประเภทหนึ่ง |
| `Admin` | `User` | Generalization (สืบทอด) | — | ผู้ดูแลระบบเป็นผู้ใช้ประเภทหนึ่ง |
| `Customer` | `Booking` | Association (มีทิศทาง) | 1 → 0..* | ลูกค้า 1 คนจองได้หลายครั้ง |
| `Booking` | `Ticket` | **Composition** | 1 ◆→ 1..* | ตั๋วอยู่ได้เฉพาะภายใต้ใบจอง ถ้าลบใบจองตั๋วหายไปด้วย |
| `Booking` | `Payment` | **Composition** | 1 ◆→ 1 | การชำระเงินผูกกับใบจองเสมอ |
| `Booking` | `Showtime` | Association | 0..* → 1 | ใบจองอ้างถึงรอบฉาย 1 รอบ |
| `Booking` | `Promotion` | Association | 0..* — 0..1 | ใบจองอาจใช้โปรโมชันหรือไม่ก็ได้ |
| `Ticket` | `Seat` | Association | 0..1 → 1 | ตั๋ว 1 ใบผูกกับที่นั่ง 1 ที่ |
| `Cinema` | `Theater` | **Composition** | 1 ◆→ 1..* | โรงฉายเป็นส่วนหนึ่งของสาขา |
| `Theater` | `Seat` | **Composition** | 1 ◆→ 1..* | ที่นั่งเป็นส่วนหนึ่งของโรงฉาย |
| `Theater` | `Showtime` | **Aggregation** | 1 ◇→ 0..* | รอบฉายใช้โรงฉาย แต่มีอยู่ได้อิสระ |
| `Movie` | `Showtime` | Association | 1 → 0..* | หนัง 1 เรื่องมีได้หลายรอบฉาย |
| `Payment` | `PaymentMethod` | Association | 1 → 1 | การชำระเงินเลือกใช้ 1 ช่องทาง |
| `CreditCardPayment` | `PaymentMethod` | Realization | — | implement interface |
| `QRPromptPayPayment` | `PaymentMethod` | Realization | — | implement interface |
| `EWalletPayment` | `PaymentMethod` | Realization | — | implement interface |
| `Customer` | `Review` | Association | 1 → 0..* | ลูกค้าเขียนรีวิวได้หลายรายการ |
| `Movie` | `Review` | Association | 1 → 0..* | หนังถูกรีวิวได้หลายรายการ |
| `Customer` | `Notification` | Association | 1 → 0..* | ลูกค้าได้รับแจ้งเตือนหลายรายการ |
| `Admin` | `Movie` / `Promotion` | Dependency | — | ผู้ดูแลเรียกใช้เพื่อจัดการข้อมูล |

### ข้อสังเกตเรื่อง Composition vs Aggregation

* **Composition (◆ ทึบ)** ใช้เมื่อ "ส่วนย่อยอยู่ไม่ได้ถ้าไม่มีส่วนใหญ่" เช่น `Ticket` ไม่มีความหมายถ้าไม่มี `Booking`, `Seat` ไม่มีอยู่ถ้าไม่มี `Theater`
* **Aggregation (◇ โปร่ง)** ใช้เมื่อทั้งสองฝั่งมีวงจรชีวิตของตัวเอง เช่น `Showtime` ถูกย้ายไปโรงฉายอื่นได้ และยังคงอยู่แม้ปิดปรับปรุงโรงฉายนั้น

---

## 4. ตัวอย่างลำดับการทำงาน (ตรวจสอบความถูกต้องของไดอะแกรม)

1. `Customer.searchMovie("...")` → คืนค่า `List<Movie>`
2. `Movie.getShowtimes(date)` → คืนค่า `List<Showtime>`
3. `Showtime.getAvailableSeats()` → คืนค่า `List<Seat>` ที่ `status = AVAILABLE`
4. `Customer.createBooking(showtime, seats)` → สร้าง `Booking` สถานะ `PENDING` และเรียก `Seat.lock()` ทุกที่นั่ง
5. `Booking.applyPromotion(promotion)` → เรียก `Promotion.isValid()` และ `Promotion.calcDiscount()`
6. `Booking.calculateTotal()` → `subTotal - discount = totalAmount`
7. `Payment.pay()` → เรียก `PaymentMethod.authorize()` แล้ว `capture()`
8. เมื่อชำระสำเร็จ → `Booking.confirm()` เปลี่ยนสถานะเป็น `CONFIRMED`, `Seat.status = BOOKED`, `Ticket.issue()` สร้าง QR Code และ `Notification.send()` แจ้งลูกค้า
9. หากหมดเวลา (`expireTime`) → `Booking.cancel()` และ `Seat.release()` คืนที่นั่งเข้าระบบ
