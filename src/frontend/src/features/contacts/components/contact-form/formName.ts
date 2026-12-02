/** Stored full-name value and whether it overrides the composed name. */
export interface FormName {
  fullName: string;
  isFullNameCustom: boolean;
}

/** Name state of a person, and the structure name made from it. */
export type PersonName = FormName & { structureName: string };

/**
 * The form name of a person after a switch from a structure. Restore the
 * previous person-name state if the structure name is unchanged. Otherwise,
 * or with no previous state, retain the structure name as a custom full name.
 */
export const personNameAfterStructure = (
  structureName: string,
  before: PersonName | null,
): FormName =>
  before && before.structureName === structureName
    ? { fullName: before.fullName, isFullNameCustom: before.isFullNameCustom }
    : { fullName: structureName, isFullNameCustom: true };
