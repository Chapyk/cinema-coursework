erDiagram
    direction TB

    CLIENT ||--o{ ORDER : ""
    ORDER ||--o{ PAYMENT : ""
    ORDER ||--o{ TICKET : ""
    HALL ||--o{ SEAT : ""
    HALL ||--o{ SCREENING : ""
    SEAT ||--o{ TICKET : ""
    SCREENING ||--o{ TICKET : ""
    MOVIE ||--o{ SCREENING : ""
    GENRE ||--o{ MOVIE_GENRE : ""
    MOVIE ||--o{ MOVIE_GENRE : ""

    CLIENT {
        integer clientid PK
        varchar(100) fullname
        varchar(100) email UK
        varchar(20) phone UK
    }

    ORDER {
        integer orderid PK
        integer clientid FK
        timestamp orderdate
        varchar(20) status
    }

    PAYMENT {
        integer paymentid PK
        integer orderid FK
        numeric amount "10,2"
        timestamp paymentdate
        varchar(50) paymentmethod
    }

    HALL {
        integer hallid PK
        varchar(50) hallname
        integer totalseats
    }

    SEAT {
        integer seatid PK
        integer hallid FK
        integer rownumber
        integer seatnumber
        varchar(50) seattype
    }

    TICKET {
        integer ticketid PK
        integer orderid FK
        integer seatid FK
        integer screeningid FK
        numeric price "8,2"
    }

    SCREENING {
        integer screeningid PK
        integer movieid FK
        integer hallid FK
        timestamp showtime
    }

    GENRE {
        integer genreid PK
        varchar(100) genrename UK
    }

    MOVIE_GENRE {
        integer movieid PK,FK
        integer genreid PK,FK
    }

    MOVIE {
        integer movieid PK
        varchar(150) title
        integer releaseyear
        numeric baseprice "8,2"
    }
