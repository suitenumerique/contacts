/** Stored full-name value and whether it overrides the composed name. */
export interface FormName {
  fullName: string;
  isFullNameCustom: boolean;
}

/**
 * The form name of a person after a switch from a structure. Restore the
 * previous person-name state if the structure name is unchanged. Otherwise,
 * or with no previous state, retain the structure name as a custom full name.
 */
export const personNameAfterStructure = (
  structureName: string,
  before: (FormName & { structureName: string }) | null,
): FormName =>
  before && before.structureName === structureName
    ? { fullName: before.fullName, isFullNameCustom: before.isFullNameCustom }
    : { fullName: structureName, isFullNameCustom: true };
