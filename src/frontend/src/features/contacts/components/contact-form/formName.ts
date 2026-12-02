/** Stored full-name value and whether it overrides the composed name. */
export interface FormName {
  fullName: string;
  isFullNameCustom: boolean;
}

/** Name state of a person, and the organization name made from it. */
export type PersonName = FormName & { organizationName: string };

/**
 * The form name of a person after a switch from an organization. Restore the
 * previous person-name state if the organization name is unchanged. Otherwise,
 * or with no previous state, retain the organization name as a custom full name.
 */
export const personNameAfterOrganization = (
  organizationName: string,
  before: PersonName | null,
): FormName =>
  before && before.organizationName === organizationName
    ? { fullName: before.fullName, isFullNameCustom: before.isFullNameCustom }
    : { fullName: organizationName, isFullNameCustom: true };
