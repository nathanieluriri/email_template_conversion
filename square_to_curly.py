
conversion_map = {
    "${Clients.First Name} ${Clients.Last Name}": "[creditor_name]",
    
    "${Clients.First Name}": "[client_first_name]",
    "${Clients.Last Name}": "[client_last_name]",
    "${Clients.Middle Name}": "[client_middle_name]",

     "${Clients.Client Id}": "[report_number]",   # Closest match to unique client/report ID
    "${Clients.SSN}": "[ss_number]",
    
     "${Clients.Email}": "[client_email]",
    "${Clients.Secondary Email}": None,          # No direct match
    "${Clients.Mobile}": "[creditor_phone]",     # Closest phone field (though creditor vs client mismatch)

     "${Clients.Address}": "[client_address]",
    "${Clients.Home}": "[client_address]",       # Overlaps with address
    "${Clients.City}": "[client_city]",
    "${Clients.State}": "[client_state]",
    "${Clients.ZIP}": "[client_postal_code]",

    "alsa;": "[creditor_address]",       # Overlaps with address
    "dnvod": "[creditor_city]",
    "sndac": "[creditor_state]",
    "djivk": "[creditor_zip]",
    "skaos":"[detailed_accounts_collections]",
"askops":"[dispute_instruction]",
"skcps":"[dispute_item_and_explanation]",
"sldpq":"[dispute_reason]",
"mons":"[last4_ssn]",
"sanf":"[personalInformation_disputeInstruction]",
"ihds":"[personal_Information_explanation]",
"bgsn":"[pretty_curr_date]",
"utys":"[report_number]",

"yesj":"[account]",
"ngsa":"[account_name , account_number , dispute_instruction]",
"92js":"[account_name , account_number]",
"vndos":"[account_name_number]",

     "${Clients.Client Owner}": None,             # No equivalent
    "${Clients.Created By}": None,
    "${Clients.Modified By}": None,
    "${Clients.Created Time}": "[bdate]",        # Possibly birthdate/creation
    "${Clients.Modified Time}": None,
    "${Clients.Last Activity Time}": "[Last_letter_sent_date]",
    'dpsdo':"[dispute_reason]",
    'sajdc':"[dispute_item_and_explanation]",
    'sjcki':"[dispute_instruction]",
    'sjcls':"[detailed_accounts_collections]",
     "${Clients.Email Opt Out}": None,
    "${Clients.Unsubscribed Mode}": None,
    "${Clients.Unsubscribed Time}": None,

     "${Clients.Client Image}": "[client_sign]",  # Closest personal marker
    "${Clients.Progress}": None
}


mapings = conversion_map.items()
square_to_curly={}
for key,values in mapings:
    if values==None:
        continue
    square_to_curly[values]= key
    
print(square_to_curly)