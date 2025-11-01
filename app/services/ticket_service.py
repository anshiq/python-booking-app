from typing import List

from app.models.ticket import Ticket
from app.models.seat import Seat
from app.models.show import Show
from app.models.movie import MovieElastic
from app.models.theatre import Theatre
from app.models.screen import Screen
from app.repositories.ticket_repository import TicketRepository
from app.repositories.show_repository import ShowRepository
from app.repositories.seat_repository import SeatRepository
from app.repositories.movie_repository import MovieElasticRepository
from app.repositories.theatre_repository import TheatreRepository
from app.repositories.screen_repository import ScreenRepository
from app.schemas.ticket_dto import TicketDto, TicketResponseDto
from app.schemas.all_movie_shows import AllMovieShows
from app.utils.helpers import make_ticket, make_ticket_response, make_all_movie_shows
from app.exceptions.handlers import PostExceptions, ErrorResults
from app.payment.payment_provider import PaymentProvider
from app.payment.payment_factory import PaymentProviderFactory
from app.middleware.user_context import UserContext
from app.config.database import get_db1_database


class TicketService:
    def __init__(self):
        db = get_db1_database()
        self.ticket_repository = TicketRepository(db)
        self.show_repository = ShowRepository(db)
        self.seat_repository = SeatRepository(db)
        self.movie_elastic_repository = MovieElasticRepository(db)
        self.theatre_repository = TheatreRepository(db)
        self.screen_repository = ScreenRepository(db)
        self.seat_service = SeatService()

    def book_ticket(self, ticket_dto: TicketDto) -> Ticket:
        if self.seat_service.if_seat_available(ticket_dto.show_id, ticket_dto.seat_number):
            raise PostExceptions(ErrorResults.SEAT_NOT_AVAILABLE)

        seat = self.seat_repository.find_by_number_and_show_id(ticket_dto.show_id, ticket_dto.seat_number)
        show = self.show_repository.find_by_id(ticket_dto.show_id)

        if not seat or not show:
            raise PostExceptions(ErrorResults.SEAT_NOT_AVAILABLE)

        price = 0
        for st in show.seat_type:
            if st.type == seat.seat_type:
                price = st.price
                break

        payment_service = PaymentProviderFactory.get_payment_processor(PaymentProvider.PAYTM)
        if payment_service:
            payment_service.process_payment(price)

        self.seat_service.change_status_of_seat(True, ticket_dto.show_id, ticket_dto.seat_number)

        ticket = make_ticket(ticket_dto, price, seat)
        return self.ticket_repository.save(ticket)

    def all_tickets(self, user_id: str = None) -> List[TicketResponseDto]:
        if user_id is None:
            user_id = UserContext.get_user_thread_id()

        tickets = self.ticket_repository.find_by_booked_by_user_id(user_id)
        results = []

        for ticket in tickets:
            show = self.show_repository.find_by_id(ticket.show_id)
            if not show:
                continue

            movie_el = self.movie_elastic_repository.find_by_id(show.movie_id)
            theatre = self.theatre_repository.find_by_id(show.theatre_id)
            screen = self.screen_repository.find_by_id(show.screen_id)

            if not (movie_el and theatre and screen):
                continue

            all_movie_shows = make_all_movie_shows(movie_el, theatre, screen)
            ticket_response = make_ticket_response(ticket, show, all_movie_shows)
            results.append(ticket_response)

        return results

    def cancel_ticket(self, ticket_id: str) -> str:
        ticket = self.ticket_repository.find_by_id(ticket_id)
        if ticket:
            self.seat_service.change_status_of_seat(False, ticket.show_id, ticket.seat_number)
            self.ticket_repository.delete_by_id(ticket_id)
            return "Ticket Cancelled Successfully"
        return "No Ticket Found"
