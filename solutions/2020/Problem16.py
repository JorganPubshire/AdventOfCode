from common.common import Solution


class TicketValidator:
    rules = None
    your_ticket = None
    nearby_tickets = None

    def __init__(self, ticket_data):
        self.rules = ticket_data['rules']
        self.your_ticket = ticket_data['your_ticket']
        self.nearby_tickets = ticket_data['nearby_tickets']

    def ticket_error_rate(self):
        error_rate = 0
        for ticket in self.nearby_tickets:
            error_rate += sum(self.get_invalid_ticket_values(ticket))
        return error_rate

    def get_field_ordering(self):
        field_ordering = [None] * len(self.your_ticket)
        for ticket in self.nearby_tickets:
            valid_rules = []
            for val in ticket:
                pass

    def get_invalid_ticket_values(self, ticket, banned_rules=[]):
        invalid_values = []
        for value in ticket:
            match = False
            for rule_name in self.rules:
                if rule_name in banned_rules:
                    continue
                for rule_range in self.rules[rule_name]:
                    if rule_range[0] <= value <= rule_range[1]:
                        match = True
                        break
                if match:
                    break
            if not match:
                invalid_values.append(value)
        return invalid_values

class Problem16(Solution):
                        
    def parse_input(self, input_data):
        rules = {}
        your_ticket = []
        nearby_tickets = []
        mode = 0
        
        for line in input_data:
            if line.strip() == "":
                mode += 1
                continue
            elif mode == 0:
                rule_parts = line.split(":")
                rules[rule_parts[0].strip()] = [list(map(int, comp.split("-"))) for comp in rule_parts[1].split(" or ")]
            elif mode == 1:
                if line == "your ticket:":
                    continue
                your_ticket = list(map(int, line.split(',')))
            elif mode == 2:
                if line == "nearby tickets:":
                    continue
                nearby_tickets.append(list(map(int, line.split(','))))
        return {"rules": rules, "your_ticket": your_ticket, "nearby_tickets": nearby_tickets}


    def part1(self, input_data):
        validator = TicketValidator(input_data)
        return validator.ticket_error_rate()
    
    def part2(self, input_data):
        pass
        
Problem16().solve()