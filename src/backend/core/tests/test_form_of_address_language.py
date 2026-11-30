"""Tests for the language of the form of address in the exports."""

# pylint: disable=missing-function-docstring

from django.utils import translation

import pytest

from core import factories, models
from core.services import jscontact
from core.services.vcf_service import parse_vcf, serialize_contacts

pytestmark = pytest.mark.django_db


def _contact(form_of_address="ms"):
    user = factories.UserFactory()
    return models.Contact.objects.create(
        owner=user,
        organization=user.organization,
        form_of_address=form_of_address,
        honorific_prefix="Dr",
        given_name="Ada",
        family_name="Lovelace",
    )


def _n_line(contact):
    output = serialize_contacts([contact])
    return next(line for line in output.split("\r\n") if line.startswith("N:"))


def _titles(contact):
    components = jscontact.contact_card(contact)["name"]["components"]
    return [c["value"] for c in components if c["kind"] == "title"]


@pytest.mark.parametrize(
    "language, mr, ms",
    [
        ("fr", "M.", "Mme"),
        ("en", "Mr", "Ms"),
        ("nl", "Dhr.", "Mevr."),
        ("en-us", "Mr", "Ms"),
        ("de", "M.", "Mme"),
    ],
)
def test_the_exports_use_the_export_language(settings, language, mr, ms):
    settings.CONTACTS_EXPORT_LANGUAGE = language
    for form_of_address, honorific in (("mr", mr), ("ms", ms)):
        contact = _contact(form_of_address)
        assert _n_line(contact) == f"N:Lovelace;Ada;;{honorific},Dr;"
        assert _titles(contact) == [honorific, "Dr"]


def test_the_default_export_language_is_french():
    assert _titles(_contact()) == ["Mme", "Dr"]


@pytest.mark.parametrize("request_language", ["en-us", "fr-fr", "nl-nl"])
def test_the_language_of_the_request_does_not_change_the_card(
    settings, request_language
):
    settings.CONTACTS_EXPORT_LANGUAGE = "en"
    contact = _contact()
    with translation.override(request_language):
        assert _n_line(contact) == "N:Lovelace;Ada;;Ms,Dr;"
        assert _titles(contact) == ["Ms", "Dr"]


@pytest.mark.parametrize("language", list(models.FORM_OF_ADDRESS_ABBREVIATIONS))
def test_an_exported_honorific_reads_back_as_the_form_of_address(settings, language):
    settings.CONTACTS_EXPORT_LANGUAGE = language
    for form_of_address in ("mr", "ms"):
        output = serialize_contacts([_contact(form_of_address)])
        (card,), _errors = parse_vcf(output)
        assert card["form_of_address"] == form_of_address
        assert card["honorific_prefix"] == "Dr"


def test_a_contact_with_no_form_of_address_has_no_honorific(settings):
    settings.CONTACTS_EXPORT_LANGUAGE = "en"
    contact = _contact("")
    assert _n_line(contact) == "N:Lovelace;Ada;;Dr;"
    assert _titles(contact) == ["Dr"]
